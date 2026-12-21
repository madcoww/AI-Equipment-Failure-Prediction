import math

import cv2 as cv
import mediapipe as mp


mp_pose = mp.solutions.pose
mp_drawing = mp.solutions.drawing_utils
mp_styles = mp.solutions.drawing_styles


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


cap = cv.VideoCapture(0, cv.CAP_DSHOW)
if not cap.isOpened():
    raise RuntimeError("카메라를 열 수 없습니다. 카메라 연결을 확인하세요.")

print("카메라 앞에서 서기, 스쿼트, 한 팔/양팔 들기를 해보세요. 종료: q")

try:
    with mp_pose.Pose(
        model_complexity=1,
        smooth_landmarks=True,
        enable_segmentation=False,
        min_detection_confidence=0.5,
        min_tracking_confidence=0.5,
    ) as pose:
        while True:
            ret, frame = cap.read()
            if not ret:
                raise RuntimeError("카메라 프레임을 읽지 못했습니다.")

            height, width = frame.shape[:2]
            rgb_frame = cv.cvtColor(frame, cv.COLOR_BGR2RGB)
            result = pose.process(rgb_frame)
            pose_landmarks = result.pose_landmarks

            if pose_landmarks:
                mp_drawing.draw_landmarks(
                    frame,
                    pose_landmarks,
                    mp_pose.POSE_CONNECTIONS,
                    landmark_drawing_spec=mp_styles.get_default_pose_landmarks_style(),
                )

            display = cv.flip(frame, 1)
            pose_label = classify_pose(pose_landmarks, width, height)
            color = (60, 220, 60) if pose_label != "MOVE OR PARTIAL" else (0, 200, 255)
            cv.putText(
                display,
                f"POSE: {pose_label}",
                (24, 48),
                cv.FONT_HERSHEY_SIMPLEX,
                1.0,
                color,
                3,
                cv.LINE_AA,
            )
            cv.putText(
                display,
                "Try: stand / squat / raise arms     Q: quit",
                (24, 84),
                cv.FONT_HERSHEY_SIMPLEX,
                0.65,
                (255, 255, 255),
                2,
                cv.LINE_AA,
            )
            cv.imshow("Pose Classifier - MediaPipe", display)

            if cv.waitKey(1) & 0xFF == ord("q"):
                break
finally:
    cap.release()
    cv.destroyAllWindows()
