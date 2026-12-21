from collections import Counter, deque
import math

import cv2 as cv
import mediapipe as mp


mp_pose = mp.solutions.pose
mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils
mp_styles = mp.solutions.drawing_styles

FINGER_TIPS = (8, 12, 16, 20)
FINGER_PIPS = (6, 10, 14, 18)


def distance_from_wrist(landmarks, index, width, height):
    point = landmarks[index]
    wrist = landmarks[0]
    return math.hypot((point.x - wrist.x) * width, (point.y - wrist.y) * height)


def classify_thumb(landmarks, width, height):
    if not landmarks:
        return None

    fingers_curled = all(
        distance_from_wrist(landmarks, tip, width, height)
        < distance_from_wrist(landmarks, pip, width, height) * 0.92
        for tip, pip in zip(FINGER_TIPS, FINGER_PIPS)
    )
    if not fingers_curled:
        return None

    thumb_tip = landmarks[4]
    thumb_mcp = landmarks[2]
    vertical_delta = (thumb_tip.y - thumb_mcp.y) * height
    horizontal_delta = abs(thumb_tip.x - thumb_mcp.x) * width
    min_vertical = max(24, height * 0.04)

    if abs(vertical_delta) < max(min_vertical, horizontal_delta * 0.85):
        return None
    if vertical_delta < -min_vertical:
        return "LIKE"
    if vertical_delta > min_vertical:
        return "DISLIKE"
    return None


def classify_gesture(hand_landmarks, width, height):
    gestures = set()
    for hand in hand_landmarks or []:
        gesture = classify_thumb(hand.landmark, width, height)
        if gesture is not None:
            gestures.add(gesture)
    if len(gestures) == 1:
        return gestures.pop()
    if len(gestures) > 1:
        return "MIXED"
    return "NONE"


def angle_at(a, b, c, width, height):
    ab = ((a.x - b.x) * width, (a.y - b.y) * height)
    cb = ((c.x - b.x) * width, (c.y - b.y) * height)
    denominator = math.hypot(*ab) * math.hypot(*cb)
    if denominator == 0:
        return 0

    cosine = (ab[0] * cb[0] + ab[1] * cb[1]) / denominator
    return math.degrees(math.acos(max(-1.0, min(1.0, cosine))))


def classify_pose(landmarks, width, height):
    if landmarks is None:
        return "NO PERSON"

    points = landmarks.landmark

    def visible(index):
        return points[index].visibility >= 0.5

    left_arm_up = (
        visible(mp_pose.PoseLandmark.LEFT_WRIST)
        and visible(mp_pose.PoseLandmark.LEFT_SHOULDER)
        and points[mp_pose.PoseLandmark.LEFT_WRIST].y
        < points[mp_pose.PoseLandmark.LEFT_SHOULDER].y - 0.04
    )
    right_arm_up = (
        visible(mp_pose.PoseLandmark.RIGHT_WRIST)
        and visible(mp_pose.PoseLandmark.RIGHT_SHOULDER)
        and points[mp_pose.PoseLandmark.RIGHT_WRIST].y
        < points[mp_pose.PoseLandmark.RIGHT_SHOULDER].y - 0.04
    )

    if left_arm_up and right_arm_up:
        return "VICTORY POSE"
    if left_arm_up or right_arm_up:
        return "ONE ARM UP"

    legs = (
        (
            mp_pose.PoseLandmark.LEFT_HIP,
            mp_pose.PoseLandmark.LEFT_KNEE,
            mp_pose.PoseLandmark.LEFT_ANKLE,
        ),
        (
            mp_pose.PoseLandmark.RIGHT_HIP,
            mp_pose.PoseLandmark.RIGHT_KNEE,
            mp_pose.PoseLandmark.RIGHT_ANKLE,
        ),
    )
    knee_angles = []
    for hip, knee, ankle in legs:
        if all(visible(index) for index in (hip, knee, ankle)):
            knee_angles.append(
                angle_at(points[hip], points[knee], points[ankle], width, height)
            )

    if len(knee_angles) == 2 and max(knee_angles) < 135:
        return "SQUAT"
    if len(knee_angles) == 2 and min(knee_angles) > 155:
        return "STANDING"
    return "MOVE OR PARTIAL"


def smooth_gesture(history, current):
    history.append(current)
    gesture, count = Counter(history).most_common(1)[0]
    return gesture if count >= 5 else "DETECTING"


cap = cv.VideoCapture(0, cv.CAP_DSHOW)
if not cap.isOpened():
    raise RuntimeError("카메라를 열 수 없습니다. 카메라 연결을 확인하세요.")

gesture_history = deque(maxlen=7)
scores = {"LIKE": 0, "DISLIKE": 0}
last_scored_gesture = None

print("엄지 위: LIKE, 엄지 아래: DISLIKE / 자세도 화면에 표시합니다.")
print("점수 초기화: r, 종료: q")

try:
    with (
        mp_pose.Pose(
            model_complexity=1,
            smooth_landmarks=True,
            enable_segmentation=False,
            min_detection_confidence=0.5,
            min_tracking_confidence=0.5,
        ) as pose,
        mp_hands.Hands(
            max_num_hands=2,
            model_complexity=0,
            min_detection_confidence=0.6,
            min_tracking_confidence=0.5,
        ) as hands,
    ):
        while True:
            ret, frame = cap.read()
            if not ret:
                raise RuntimeError("카메라 프레임을 읽지 못했습니다.")

            height, width = frame.shape[:2]
            rgb_frame = cv.cvtColor(frame, cv.COLOR_BGR2RGB)
            rgb_frame.flags.writeable = False
            pose_result = pose.process(rgb_frame)
            hand_result = hands.process(rgb_frame)
            rgb_frame.flags.writeable = True

            pose_landmarks = pose_result.pose_landmarks
            hand_landmarks = hand_result.multi_hand_landmarks

            if pose_landmarks:
                mp_drawing.draw_landmarks(
                    frame,
                    pose_landmarks,
                    mp_pose.POSE_CONNECTIONS,
                    landmark_drawing_spec=mp_styles.get_default_pose_landmarks_style(),
                )
            if hand_landmarks:
                for landmarks in hand_landmarks:
                    mp_drawing.draw_landmarks(
                        frame,
                        landmarks,
                        mp_hands.HAND_CONNECTIONS,
                        mp_styles.get_default_hand_landmarks_style(),
                        mp_styles.get_default_hand_connections_style(),
                    )

            raw_gesture = classify_gesture(hand_landmarks, width, height)
            gesture = smooth_gesture(gesture_history, raw_gesture)
            if gesture == "NONE":
                last_scored_gesture = None
            elif gesture in scores and gesture != last_scored_gesture:
                scores[gesture] += 1
                last_scored_gesture = gesture

            pose_label = classify_pose(pose_landmarks, width, height)
            gesture_color = {
                "LIKE": (60, 220, 60),
                "DISLIKE": (50, 70, 240),
            }.get(gesture, (0, 200, 255))

            display = cv.flip(frame, 1)
            cv.putText(
                display,
                f"VOTE: {gesture}",
                (24, 48),
                cv.FONT_HERSHEY_SIMPLEX,
                1.0,
                gesture_color,
                3,
                cv.LINE_AA,
            )
            cv.putText(
                display,
                f"POSE: {pose_label}",
                (24, 88),
                cv.FONT_HERSHEY_SIMPLEX,
                0.8,
                (255, 255, 255),
                2,
                cv.LINE_AA,
            )
            cv.putText(
                display,
                f"LIKE +{scores['LIKE']}    DISLIKE -{scores['DISLIKE']}",
                (24, 128),
                cv.FONT_HERSHEY_SIMPLEX,
                0.75,
                (255, 255, 255),
                2,
                cv.LINE_AA,
            )
            cv.putText(
                display,
                "Thumb up/down to vote   R: reset   Q: quit",
                (24, height - 24),
                cv.FONT_HERSHEY_SIMPLEX,
                0.65,
                (255, 255, 255),
                2,
                cv.LINE_AA,
            )
            cv.imshow("Like / Dislike + Pose Classifier", display)

            key = cv.waitKey(1) & 0xFF
            if key == ord("q") or key == 27:
                break
            if key == ord("r"):
                scores = {"LIKE": 0, "DISLIKE": 0}
                last_scored_gesture = None
                gesture_history.clear()
finally:
    cap.release()
    cv.destroyAllWindows()
