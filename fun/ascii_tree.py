# 3D ASCII 크리스마스 트리 (터미널에서 실행: python ascii_tree.py, 종료: Ctrl+C)
# 원리: 3D 점 구름(잎·장식·전구·별·선물·바닥) → y축 회전 → 원근 투영 → z-버퍼 → 밝기별 문자 + 트루컬러 + 빛 번짐
# 팁: 터미널 글씨 크기를 작게(Ctrl + 마우스 휠) 하고 창을 세로로 길게 키울수록 영상처럼 촘촘해짐
import numpy as np, os, sys, time, shutil

# 윈도우 터미널에서 ANSI 색 코드 켜기
os.system("")
rng = np.random.default_rng(7)
TAU = 2 * np.pi
RAMP = ".,:;=+*#%@"
CHARS = RAMP + "-*"   # 바닥용 '-', 별 가장자리용 '*'

Y0, Y1 = 0.12, 1.0   # 잎이 시작·끝나는 높이
RB = 0.27           # 맨 아래 반지름 (높이 대비 폭이 좁을수록 세로로 긴 트리)
TIERS = 7            # 층 수


def tree_r(y):
    # 높이 y에서 반지름: 위로 갈수록 좁아지고, 층마다 아래쪽이 넓게 퍼짐
    u = np.clip((y - Y0) / (Y1 - Y0), 0, 1)
    frac = (u * TIERS) % 1
    return RB * (1 - u) * (0.6 + 0.4 * (1 - frac) ** 1.5)


def build():
    P, N, C, K = [], [], [], []  # 위치, 법선, 색(0~1), 종류(0 음영, 1 전구, 2 별, 3 바닥)

    def add(p, n, c, k):
        P.append(p); N.append(n); C.append(np.broadcast_to(c, p.shape).astype(float).copy()); K.append(np.full(len(p), k))

    # 1) 잎: 겉면 근처에 촘촘하게 (q가 1에 가까울수록 겉면)
    n = 130000
    u = 1 - np.sqrt(rng.random(n))          # 아래쪽(넓은 곳)에 점이 더 많게
    y = Y0 + u * (Y1 - Y0)
    a = rng.uniform(0, TAU, n)
    q = rng.random(n) ** 0.3
    r = tree_r(y) * q
    frac = (u * TIERS) % 1
    y = y - 0.035 * q * (1 - frac)           # 층 끝이 살짝 처지게
    p = np.stack([np.cos(a) * r, y, np.sin(a) * r], 1) + rng.normal(0, 0.006, (n, 3))
    nrm = np.stack([np.cos(a), 0.55 + 0.4 * (1 - frac), np.sin(a)], 1) + rng.normal(0, 0.3, (n, 3))
    # 겉면은 밝게, 안쪽은 어둡게, 층 윗부분(위층 그늘)은 더 어둡게 → 층이 또렷하게 보임
    shade = (0.45 + 0.55 * q) * np.where(frac > 0.72, 0.55, 1.0) * rng.uniform(0.8, 1.15, n)
    green = np.array([0.15, 0.78, 0.28]) + rng.normal(0, 0.05, (n, 3)) * [1, 1, 0.5]
    tips = (q > 0.93) & (rng.random(n) < 0.35)           # 가지 끝은 연두색
    green[tips] = [0.45, 0.95, 0.35]
    add(p, nrm, green * shade[:, None], 0)

    # 2) 장식 공 (빨강·금색·파랑): 겉면에 붙임, 크고 많게
    cols = [[1.0, 0.12, 0.12], [1.0, 0.75, 0.12], [0.2, 0.4, 1.0]]
    for i in range(70):
        yy = Y0 + 0.03 + 0.82 * rng.random() ** 1.3
        aa = rng.uniform(0, TAU)
        rr = tree_r(yy) * 0.97
        c = np.array([np.cos(aa) * rr, yy - 0.015, np.sin(aa) * rr])
        v = rng.normal(0, 1, (260, 3)); v /= np.linalg.norm(v, axis=1, keepdims=True)
        size = rng.uniform(0.016, 0.026) * (0.6 + 0.4 * (rr / RB))   # 아래쪽 공이 더 큼
        add(c + v * size, v, cols[i % 3], 5)

    # 3) 반짝이 줄(금색): 3.5바퀴 감는 점선
    t = np.linspace(0, 1, 2500)
    yy = Y0 + 0.03 + 0.85 * t
    aa = t * 3.5 * TAU
    rr = tree_r(yy) * 1.01 + 0.004 * np.sin(t * 900)
    p = np.stack([np.cos(aa) * rr, yy - 0.01 * np.sin(t * 60), np.sin(aa) * rr], 1)
    add(p, p * [1, 0, 1] + [0, 0.3, 0], [1.0, 0.8, 0.3], 0)

    # 4) 전구 170개: 겉면 곳곳에 흩뿌림
    t = rng.random(170)
    yy = Y0 + 0.02 + 0.86 * (1 - np.sqrt(1 - t))
    aa = rng.uniform(0, TAU, 170)
    rr = tree_r(yy) * 1.02
    p = np.stack([np.cos(aa) * rr, yy, np.sin(aa) * rr], 1)
    add(p, p * [1, 0, 1], [1.0, 0.85, 0.4], 1)

    # 4) 꼭대기 별 (오각별, 두께 약간)
    m = 1500
    th = rng.uniform(0, TAU, m)
    rad = 0.05 * (0.5 + 0.5 * np.cos(5 * th)) ** 1.5 * np.sqrt(rng.random(m)) + 0.012 * np.sqrt(rng.random(m))
    p = np.stack([np.sin(th) * rad, Y1 + 0.05 + np.cos(th) * rad, rng.uniform(-0.01, 0.01, m)], 1)
    add(p, np.tile([0, 0, -1.0], (m, 1)), [1.0, 0.85, 0.35], 2)

    # 5) 기둥
    m = 1500
    a = rng.uniform(0, TAU, m); y = rng.uniform(0, Y0 + 0.02, m)
    p = np.stack([np.cos(a) * 0.045, y, np.sin(a) * 0.045], 1)
    add(p, p * [1, 0, 1], [0.5, 0.3, 0.13], 0)

    # 6) 선물 상자 (리본 포함)
    for cx, cz, sz, c in [(0.15, -0.24, 0.05, [0.85, 0.1, 0.15]), (-0.17, -0.21, 0.045, [0.15, 0.3, 0.95]),
                          (0.0, -0.32, 0.035, [0.9, 0.78, 0.2]), (0.27, 0.03, 0.04, [0.6, 0.15, 0.75]),
                          (-0.27, 0.08, 0.042, [0.1, 0.6, 0.55])]:
        m = 3000
        u3 = rng.uniform(-1, 1, (m, 3))
        ax = rng.integers(0, 3, m)
        ii = np.arange(m)
        u3[ii, ax] = np.sign(u3[ii, ax])  # 한 축을 ±1로 → 상자 표면
        nrm = np.zeros((m, 3)); nrm[ii, ax] = u3[ii, ax]
        p = u3 * sz + [cx, sz, cz]
        col = np.tile(c, (m, 1)).astype(float)
        ribbon = (np.abs(u3[:, 0]) < 0.15) | (np.abs(u3[:, 2]) < 0.15)
        col[ribbon] = [1.0, 0.85, 0.3]
        P.append(p); N.append(nrm); C.append(col); K.append(np.full(m, 4))

    # 7) 바닥: 동심원 점선
    for rad in np.linspace(0.08, 0.42, 7):
        m = int(260 * rad)
        a = np.linspace(0, TAU, m, endpoint=False)
        p = np.stack([np.cos(a) * rad, np.zeros(m), np.sin(a) * rad], 1)
        add(p, np.tile([0, 1.0, 0], (m, 1)), [0.32, 0.34, 0.4], 3)

    P, N, C, K = map(np.concatenate, (P, N, C, K))
    N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-9
    return P, N, C, K


def render(P, N, C, K, phase, ang, t, W, H, snow):
    ca, sa = np.cos(ang), np.sin(ang)
    # y축 회전
    x = P[:, 0] * ca - P[:, 2] * sa
    z = P[:, 0] * sa + P[:, 2] * ca
    nx = N[:, 0] * ca - N[:, 2] * sa
    nz = N[:, 0] * sa + N[:, 2] * ca
    # 별은 회전시키지 않고 항상 정면을 보게
    x = np.where(K == 2, P[:, 0], x)
    z = np.where(K == 2, P[:, 2], z)
    # 카메라를 살짝 위에서 내려다보게 (x축으로 기울임)
    tilt = 0.18
    yc = P[:, 1] - 0.5
    y2 = yc * np.cos(tilt) + z * np.sin(tilt)
    z2 = -yc * np.sin(tilt) + z * np.cos(tilt)
    ny2 = N[:, 1] * np.cos(tilt) + nz * np.sin(tilt)
    # 원근 투영
    D = 3.2
    f = D / (D + z2)
    sy = min(H * 0.86 / 1.2, W / 2.0)     # 화면에 맞는 배율
    col = np.round(W / 2 + x * f * sy * 2.0).astype(int)   # 글자가 세로로 길어서 가로 2배
    row = np.round(H * 0.52 - y2 * f * sy).astype(int)
    # 밝기: 왼쪽 위 앞에서 오는 빛과 법선의 내적 + 반사광
    L = np.array([-0.45, 0.55, -0.7]); L /= np.linalg.norm(L)
    dif = np.clip(nx * L[0] + ny2 * L[1] + nz * L[2], 0, 1)
    br = 0.3 + 0.7 * dif
    # 장식 공의 반짝 하이라이트 (빛과 시선 사이 방향과 법선이 가까울수록 강함)
    Hh = L + np.array([0, 0, -1.0]); Hh /= np.linalg.norm(Hh)
    spec = np.clip(nx * Hh[0] + ny2 * Hh[1] + nz * Hh[2], 0, 1) ** 25
    spec = np.where(K == 5, spec, 0)
    br = np.where(K == 5, 0.45 + 0.55 * dif, br)
    tw =0.5 + 0.5 * np.sin(t * 4 + phase)           # 전구 반짝임
    br = np.where(K == 1, 0.5 + 0.5 * tw, br)
    br = np.where(K == 2, 1.0, br)
    br = np.where(K == 3, 0.35, br)
    br = np.where(K == 4, 0.55 + 0.45 * dif, br)   # 선물은 밝게
    ok = (col >= 0) & (col < W) & (row >= 0) & (row < H)
    # z-버퍼: 먼 점부터 칠하고 가까운 점이 덮어쓰게
    order = np.argsort(-z2[ok])
    sel = np.nonzero(ok)[0][order]
    idx = row[sel] * W + col[sel]
    ch = np.full(W * H, -1)
    rgb = np.zeros((W * H, 3))
    kind = np.full(W * H, -1)
    who = np.full(W * H, -1)
    # 눈 (가장 뒤)
    sidx = snow[:, 1].astype(int) * W + snow[:, 0].astype(int)
    ch[sidx] = 0
    rgb[sidx] = 0.45
    b = br[sel]
    ch[idx] = np.clip((b * (len(RAMP) - 1)).astype(int), 0, len(RAMP) - 1)
    rgb[idx] = C[sel] * (0.35 + 1.05 * b[:, None]) + spec[sel][:, None] * 0.9
    kind[idx] = K[sel]
    who[idx] = sel
    # 장식 공은 꽉 찬 문자, 하이라이트는 '@'
    o = np.nonzero(kind == 5)[0]
    ch[o] = np.where(spec[who[o]] > 0.4, len(RAMP) - 1, np.where(b_o := br[who[o]] > 0.7, RAMP.index("%"), RAMP.index("#")))
    # 전구는 '@', 별은 가운데 '@'·가장자리 '*', 바닥은 '-'
    ch[kind == 1] = len(RAMP) - 1
    star = np.nonzero(kind == 2)[0]
    if len(star):
        sp = P[who[star]]
        dist = np.hypot(sp[:, 0], sp[:, 1] - (Y1 + 0.05))
        ch[star] = np.where(dist < 0.025, len(RAMP) - 1, CHARS.index("*"))
    ch[kind == 3] = CHARS.index("-")
    # 선물은 면 밝기에 따라 꽉 찬 문자만 사용
    g = kind == 4
    ch[g] = np.array([RAMP.index(c) for c in "=#%@"])[np.clip((ch[g] - 4) // 2, 0, 3)]

    # 빈칸 메우기: 좌우 또는 위아래가 모두 잎이면 그 칸도 잎으로 채움 (2번 반복)
    for _ in range(2):
        chg, kg, rg = ch.reshape(H, W), kind.reshape(H, W), rgb.reshape(H, W, 3)
        leaf = kg == 0
        hole = kg == -1
        fillLR = np.zeros((H, W), bool); fillLR[:, 1:-1] = hole[:, 1:-1] & leaf[:, :-2] & leaf[:, 2:]
        fillUD = np.zeros((H, W), bool); fillUD[1:-1, :] = hole[1:-1, :] & leaf[:-2, :] & leaf[2:, :]
        rr, cc = np.nonzero(fillLR)
        chg[rr, cc] = chg[rr, cc - 1]; rg[rr, cc] = (rg[rr, cc - 1] + rg[rr, cc + 1]) / 2; kg[rr, cc] = 0
        rr, cc = np.nonzero(fillUD & ~fillLR)
        chg[rr, cc] = chg[rr - 1, cc]; rg[rr, cc] = (rg[rr - 1, cc] + rg[rr + 1, cc]) / 2; kg[rr, cc] = 0

    # 빛 번짐: 보이는 전구·별 주변 칸에 따뜻한 색을 더함
    # (주변 9x5칸 모양의 가중치를 모든 전구에 한 번에 더함)
    gl = np.zeros(W * H)
    lit = np.nonzero((kind == 1) | (kind == 2))[0]
    r0, c0 = np.divmod(lit, W)
    s = np.where(kind[lit] == 2, 0.12, 0.5 * tw[who[lit]])
    for dy in range(-2, 3):
        for dx in range(-4, 5):
            w = np.exp(-((dy * 2.0) ** 2 + dx ** 2) / 6.0)
            rr, cc = r0 + dy, c0 + dx
            okk = (rr >= 0) & (rr < H) & (cc >= 0) & (cc < W)
            np.add.at(gl, rr[okk] * W + cc[okk], w * s[okk])
    glow = gl[:, None] * np.array([1.0, 0.78, 0.35])
    # 전구 바로 양옆은 '*'로 키워서 크게 보이게
    lr, lc = np.divmod(np.nonzero(kind == 1)[0], W)
    for dc in (-1, 1):
        cc = np.clip(lc + dc, 0, W - 1)
        j = lr * W + cc
        keep = kind[j] != 1
        ch[j[keep]] = CHARS.index("*")
        rgb[j[keep]] = rgb[lr * W + lc][keep] * 0.85
    rgb = np.clip(rgb + glow, 0, 1)
    empty_glow = (ch < 0) & (glow.max(1) > 0.12)
    ch[empty_glow] = 0

    lines = [f"\033[38;2;150;150;150mrotation {np.degrees(ang) % 360:6.1f}°   lights 170   letters {int((ch > 0).sum()):,}\033[0m"]
    # 색을 8단계씩 묶어서 색 코드 출력 횟수를 줄임 (속도), 파이썬 리스트로 바꿔서 반복
    rgb8 = ((rgb * 255).astype(int) // 8 * 8).tolist()
    chl = ch.tolist()
    for r in range(H):
        s, last = [], None
        for i in range(r * W, r * W + W):
            k = chl[i]
            if k < 0:
                s.append(" ")
            else:
                c3 = rgb8[i]
                if c3 != last:
                    s.append("\033[38;2;%d;%d;%dm" % tuple(c3))
                    last = c3
                s.append(CHARS[k])
        lines.append("".join(s) + "\033[0m")
    return "\n".join(lines)


def main():
    P, N, C, K = build()
    phase = rng.uniform(0, TAU, len(P))
    size = shutil.get_terminal_size((100, 50))
    W, H = min(size.columns - 1, 260), min(size.lines - 2, 140)
    snow = np.stack([rng.uniform(0, W, W * H // 60), rng.uniform(0, H, W * H // 60)], 1)
    if "--once" in sys.argv:
        print(render(P, N, C, K, phase, 0.5, 0.0, W, H, snow))
        return
    print("\033[2J\033[?25l", end="")  # 화면 지우기, 커서 숨기기
    t0 = time.time()
    try:
        while True:
            t = time.time() - t0
            snow[:, 1] = (snow[:, 1] + 0.2) % H
            snow[:, 0] = (snow[:, 0] + 0.1 * np.sin(t + snow[:, 1])) % W
            sys.stdout.write("\033[H" + render(P, N, C, K, phase, t * 0.7, t, W, H, snow))
            sys.stdout.flush()
            time.sleep(max(0, 1 / 30 - (time.time() - t0 - t)))
    except KeyboardInterrupt:
        print("\033[0m\033[?25h")


if __name__ == "__main__":
    main()
