"""Synthesized noir music bed and sound effects (no samples, no licenses), plus the final mix."""
import numpy as np
from scipy import signal

SR = 48000
rng = np.random.default_rng(7)


def _t(dur):
    return np.arange(int(dur * SR)) / SR


def _lp(x, hz, order=2):
    b, a = signal.butter(order, hz / (SR / 2), "low")
    return signal.lfilter(b, a, x)


def _hp(x, hz, order=2):
    b, a = signal.butter(order, hz / (SR / 2), "high")
    return signal.lfilter(b, a, x)


def _bp(x, lo, hi, order=2):
    b, a = signal.butter(order, [lo / (SR / 2), hi / (SR / 2)], "band")
    return signal.lfilter(b, a, x)


def _norm(x, peak=1.0):
    m = np.max(np.abs(x)) or 1.0
    return x / m * peak


def _note(f):
    return 440.0 * 2 ** ((f - 69) / 12)


# ---------------------------------------------------------------- sfx
def sfx_whoosh(dur=0.45):
    t = _t(dur)
    n = rng.standard_normal(len(t))
    env = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 2
    lo, hi = _lp(n, 600), _lp(n, 3500)
    mix = lo * (1 - t / dur) + hi * (t / dur)
    return _norm(mix * env, 0.5)


def sfx_hit(dur=2.2):
    t = _t(dur)
    f = 45 + 80 * np.exp(-t * 18)
    boom = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 2.4)
    click = _hp(rng.standard_normal(len(t)), 1500) * np.exp(-t * 60) * 0.5
    tail = _lp(rng.standard_normal(len(t)), 400) * np.exp(-t * 1.8) * 0.6
    return _norm(boom + click + tail, 0.9)


def sfx_glass(dur=1.2):
    t = _t(dur)
    out = _hp(rng.standard_normal(len(t)), 3000) * np.exp(-t * 18) * 0.7
    for _ in range(14):
        start = rng.uniform(0, 0.35)
        f = rng.uniform(2500, 7500)
        tt = np.clip(t - start, 0, None)
        out += (t > start) * np.sin(2 * np.pi * f * tt) * np.exp(-tt * rng.uniform(10, 25)) * 0.25
    return _norm(out, 0.6)


def sfx_click(dur=0.25):
    t = _t(dur)
    c = _hp(rng.standard_normal(len(t)), 2000) * np.exp(-t * 120)
    c2 = np.sin(2 * np.pi * 1800 * t) * np.exp(-t * 80) * 0.4
    shift = np.roll(c * 0.7, int(0.06 * SR))
    return _norm(c + c2 + shift, 0.6)


def sfx_static(dur=0.9):
    t = _t(dur)
    n = _bp(rng.standard_normal(len(t)), 800, 6000)
    trem = 0.6 + 0.4 * (np.sin(2 * np.pi * 17 * t) > 0)
    env = np.minimum(1, t / 0.03) * np.minimum(1, (dur - t) / 0.2)
    return _norm(n * trem * env, 0.35)


def sfx_riser(dur=2.0):
    t = _t(dur)
    f = 180 * (6 ** (t / dur))
    tone = np.sin(2 * np.pi * np.cumsum(f) / SR)
    n = _bp(rng.standard_normal(len(t)), 500, 5000)
    env = (t / dur) ** 2
    return _norm((tone * 0.5 + n * 0.6) * env, 0.55)


def sfx_end(dur=3.5):
    t = _t(dur)
    hit = np.zeros(len(t))
    h = sfx_hit(2.2)
    hit[: len(h)] = h
    drone = sum(np.sin(2 * np.pi * _note(m) * t) for m in (38, 45, 50)) * np.exp(-t * 0.8) * 0.3
    return _norm(hit + drone, 0.9)


def sfx_tick(dur=2.4, rate=2.0):
    t = _t(dur)
    out = np.zeros(len(t))
    tl = int(0.03 * SR)
    tt = np.arange(tl) / SR
    tick = _hp(rng.standard_normal(tl), 2500) * np.exp(-tt * 250) + np.sin(2 * np.pi * 3200 * tt) * np.exp(-tt * 300) * 0.5
    for k in range(int(dur * rate)):
        a = int(k / rate * SR)
        out[a:a + tl] += tick * (0.7 if k % 2 else 1.0)
    return _norm(out, 0.7)


def sfx_tick1(dur=0.3):
    t = _t(dur)
    c = _hp(rng.standard_normal(len(t)), 2500) * np.exp(-t * 200)
    tone = np.sin(2 * np.pi * 2200 * t) * np.exp(-t * 60) * 0.6
    return _norm(c + tone, 0.8)


def sfx_thunder(dur=3.2):
    """Close lightning: sharp crack then a long rolling rumble."""
    t = _t(dur)
    crack = _hp(rng.standard_normal(len(t)), 1200) * np.exp(-t * 22)
    rumble_env = np.exp(-t * 1.1) * (0.6 + 0.4 * np.abs(np.sin(2 * np.pi * 1.7 * t + rng.uniform(0, 3))))
    rumble = _lp(rng.standard_normal(len(t)), 180, 4) * rumble_env * 3.0
    boom = np.sin(2 * np.pi * np.cumsum(38 + 40 * np.exp(-t * 8)) / SR) * np.exp(-t * 2.2) * 0.7
    att = np.minimum(1, t / 0.004)
    return _norm((crack * 0.8 + rumble + boom) * att, 0.95)


def ambience_rain_train(dur):
    """Rain on the windows + a train rolling on rails (rumble and clickety-clack)."""
    t = _t(dur)
    n = len(t)
    rain = _bp(rng.standard_normal(n), 900, 7000) * (0.8 + 0.2 * np.sin(2 * np.pi * 0.23 * t))
    drops = np.zeros(n)
    for _ in range(int(dur * 25)):
        a = int(rng.uniform(0, dur) * SR)
        ln = int(0.012 * SR)
        if a + ln < n:
            drops[a:a + ln] += rng.standard_normal(ln) * np.exp(-np.arange(ln) / (0.002 * SR)) * rng.uniform(0.2, 0.6)
    rain = rain * 0.25 + _hp(drops, 2000) * 0.5
    rumble = _lp(rng.standard_normal(n), 120, 4) * 2.2 * (1 + 0.15 * np.sin(2 * np.pi * 0.9 * t))
    clack = np.zeros(n)
    cl = int(0.05 * SR)
    ct = np.arange(cl) / SR
    hit = _bp(rng.standard_normal(cl), 150, 1500) * np.exp(-ct * 60)
    period = 1.05
    k = 0
    while k * period < dur:
        for off, g in ((0.0, 1.0), (0.13, 0.8)):
            a = int((k * period + off) * SR)
            if a + cl < n:
                clack[a:a + cl] += hit * g
        k += 1
    return _norm(rain + rumble + clack * 0.9, 1.0)


def sfx_clink(dur=0.9):
    """Two glasses touching: bright inharmonic partials with a fast decay."""
    t = _t(dur)
    out = np.zeros(len(t))
    for start, g in ((0.0, 1.0), (0.11, 0.55)):
        tt = np.clip(t - start, 0, None)
        on = t >= start
        for f, d in ((2240, 7), (3190, 9), (4630, 12), (5870, 15), (7350, 18)):
            out += on * np.sin(2 * np.pi * f * tt) * np.exp(-tt * d) * g / (1 + f / 4000)
        out += on * _hp(rng.standard_normal(len(t)), 4000) * np.exp(-tt * 300) * 0.3 * g
    return _norm(out, 0.7)


def ambience_station_cold(dur):
    """Train idling at a frozen station: engine idle, muffled cold wind outside, heater hum inside."""
    t = _t(dur)
    n = len(t)
    idle = sum(np.sin(2 * np.pi * f * t + ph) * g for f, g, ph in ((41, 1.0, 0), (82, 0.5, 1.1), (123, 0.25, 2.3)))
    idle *= 1 + 0.08 * np.sin(2 * np.pi * 3.1 * t)
    idle = idle * 0.5 + _lp(rng.standard_normal(n), 140, 4) * 1.2
    gust = np.clip(0.5 + 0.5 * np.sin(2 * np.pi * 0.17 * t + 0.6) + 0.25 * np.sin(2 * np.pi * 0.41 * t), 0.15, 1.2)
    wind = _lp(_bp(rng.standard_normal(n), 150, 1400), 600, 2) * gust * 2.2
    heater = np.sin(2 * np.pi * 120 * t) * 0.12 + _bp(rng.standard_normal(n), 300, 2200) * 0.12
    return _norm(idle + wind + heater, 1.0)


def _harmonic(f_curve, n_harm=12, tilt=1.0):
    ph = 2 * np.pi * np.cumsum(f_curve) / SR
    return sum(np.sin(k * ph) / (k ** tilt) for k in range(1, n_harm + 1))


def sfx_growl(dur=1.5):
    """Small dog growl: low buzzy voice with rough amplitude flutter."""
    t = _t(dur)
    f = 95 + 12 * np.sin(2 * np.pi * 1.3 * t) + rng.normal(0, 4, len(t))
    f = _lp(f, 20)
    voice = _harmonic(f, 20, 0.8)
    rough = 0.55 + 0.45 * np.abs(np.sin(2 * np.pi * 23 * t + 0.3 * np.sin(2 * np.pi * 3 * t)))
    breath = _bp(rng.standard_normal(len(t)), 300, 2500) * 0.35
    y = _bp(voice * rough + breath, 120, 1600)
    env = np.minimum(1, t / 0.15) * np.minimum(1, (dur - t) / 0.25)
    return _norm(y * env, 0.8)


def sfx_bark(dur=0.75):
    """Two short yaps from a small terrier."""
    t = _t(dur)
    out = np.zeros(len(t))
    for start, g in ((0.0, 1.0), (0.32, 0.85)):
        tt = t - start
        on = (tt >= 0) & (tt < 0.2)
        tc = np.clip(tt, 0, 0.2)
        f = 620 - 900 * tc + 120 * np.exp(-tc * 60)
        y = _harmonic(f, 10, 1.1) + rng.standard_normal(len(t)) * 0.25 * np.exp(-tc * 25)
        env = np.minimum(1, tc / 0.008) * np.exp(-tc * 14)
        out += np.where(on, y * env * g, 0)
    out = _bp(out, 450, 3200)
    return _norm(out, 0.85)


def sfx_crackle(dur=0.6):
    """Lights failing: sharp electrical pops over a dying mains buzz."""
    t = _t(dur)
    buzz = (np.sin(2 * np.pi * 120 * t) + 0.5 * np.sin(2 * np.pi * 240 * t)) * np.exp(-t * 5) * 0.5
    pops = np.zeros(len(t))
    for _ in range(9):
        a = int(rng.uniform(0, dur * 0.7) * SR)
        ln = int(rng.uniform(0.004, 0.02) * SR)
        if a + ln < len(t):
            pops[a:a + ln] += rng.standard_normal(ln) * rng.uniform(0.5, 1.0)
    return _norm(buzz + _hp(pops, 1500), 0.8)


def sfx_hum_on(dur=0.9):
    """Lights coming back: relay click then a rising fluorescent hum."""
    t = _t(dur)
    click = _hp(rng.standard_normal(len(t)), 2000) * np.exp(-t * 150)
    hum = (np.sin(2 * np.pi * 120 * t) + 0.4 * np.sin(2 * np.pi * 360 * t)) * np.minimum(1, t / 0.15) * np.exp(-t * 2.5) * 0.4
    return _norm(click + hum, 0.7)


def sfx_clunk(dur=0.7):
    """Heavy little safe door: low metallic thud with a short ring."""
    t = _t(dur)
    thud = np.sin(2 * np.pi * np.cumsum(70 + 90 * np.exp(-t * 30)) / SR) * np.exp(-t * 12)
    ring = sum(np.sin(2 * np.pi * f * t) * np.exp(-t * d) for f, d in ((523, 9), (811, 12), (1290, 16))) * 0.25
    click = _hp(rng.standard_normal(len(t)), 1800) * np.exp(-t * 120) * 0.6
    return _norm(thud + ring + click, 0.85)


def sfx_bell(dur=1.6):
    """Small station bell: two strikes, inharmonic bell partials."""
    t = _t(dur)
    out = np.zeros(len(t))
    for start, g in ((0.0, 1.0), (0.32, 0.8)):
        tt = np.clip(t - start, 0, None)
        on = t >= start
        for ratio, d, a in ((1.0, 2.5, 1.0), (2.4, 3.5, 0.5), (3.9, 5.0, 0.3), (5.4, 7.0, 0.2)):
            out += on * np.sin(2 * np.pi * 880 * ratio * tt) * np.exp(-tt * d) * a * g
    return _norm(out, 0.7)


def sfx_buzz(dur=0.9):
    """Phone vibrating on a table: two short buzz pulses."""
    t = _t(dur)
    on = ((t < 0.32) | ((t > 0.45) & (t < 0.77))).astype(float)
    on = _lp(on, 60)
    body = (np.sin(2 * np.pi * 165 * t) + 0.6 * np.sign(np.sin(2 * np.pi * 165 * t)) * 0.4) * on
    rattle = _bp(rng.standard_normal(len(t)), 300, 1400) * on * 0.3
    return _norm(body + rattle, 0.8)


def sfx_pop(dur=0.18):
    """Incoming message bubble."""
    t = _t(dur)
    f = 900 + 500 * np.exp(-t * 40)
    y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 28)
    return _norm(y, 0.7)


def sfx_swoosh(dur=0.32):
    """Outgoing message: short rising air swoosh."""
    t = _t(dur)
    n = rng.standard_normal(len(t))
    env = np.sin(np.pi * t / dur) ** 2
    lo, hi = _bp(n, 400, 1500), _bp(n, 1500, 6000)
    return _norm((lo * (1 - t / dur) + hi * (t / dur)) * env, 0.6)


def sfx_beep(dur=0.7):
    """Low-battery warning: two soft descending beeps."""
    t = _t(dur)
    out = np.zeros(len(t))
    for start, f in ((0.0, 880), (0.28, 660)):
        tt = np.clip(t - start, 0, None)
        on = (t >= start) & (tt < 0.2)
        out += on * np.sin(2 * np.pi * f * tt) * np.minimum(1, tt / 0.01) * np.exp(-tt * 6)
    return _norm(out, 0.55)


def sfx_shutter(dur=0.35):
    """Camera shutter: two mechanical clicks."""
    t = _t(dur)
    c = _bp(rng.standard_normal(len(t)), 1500, 7000)
    env = np.exp(-t * 90) + 0.8 * np.exp(-np.clip(t - 0.09, 0, None) * 110) * (t > 0.09)
    return _norm(c * env, 0.7)


def heartbeat_track(total, start, stop, bpm=68):
    """Soft heartbeat (lub-dub) between start and stop seconds."""
    n = int(total * SR)
    out = np.zeros(n)
    beat = 60.0 / bpm
    kl = int(0.25 * SR)
    tk = np.arange(kl) / SR
    thump = np.sin(2 * np.pi * np.cumsum(48 + 30 * np.exp(-tk * 25)) / SR) * np.exp(-tk * 14)
    t = start
    while t < stop:
        for off, g in ((0.0, 1.0), (0.24, 0.65)):
            a = int((t + off) * SR)
            if a + kl < n:
                out[a:a + kl] += thump * g
        t += beat
    return out


def music_drone(dur, mute=None):
    """Low tension drone: detuned low tones + filtered air, slowly swelling."""
    t = _t(dur)
    out = np.zeros(len(t))
    for f, g in ((55, 1.0), (55.6, 0.8), (82.4, 0.45), (110.3, 0.25), (164.8, 0.12)):
        out += np.sin(2 * np.pi * f * t + rng.uniform(0, 6)) * g
    out *= 0.75 + 0.25 * np.sin(2 * np.pi * 0.08 * t)
    air = _lp(_hp(rng.standard_normal(len(t)), 200), 900) * 0.25 * (0.6 + 0.4 * np.sin(2 * np.pi * 0.13 * t + 1))
    out = out + air
    if mute:
        a, b = mute
        env = np.ones(len(t))
        fade = 0.25
        env -= np.clip((t - a) / fade, 0, 1) * np.clip((b - t) / fade, 0, 1) * 0.92
        out *= env
    return out


def ambience_lodge(dur):
    """Cozy lodge in a snowstorm: muffled wind gusts outside, fireplace crackle, the odd cup clink."""
    t = _t(dur)
    n = len(t)
    gust = np.clip(0.55 + 0.45 * np.sin(2 * np.pi * 0.11 * t + 0.4) + 0.2 * np.sin(2 * np.pi * 0.37 * t), 0.1, 1.3)
    wind = _lp(_bp(rng.standard_normal(n), 120, 1800), 700, 2) * gust * 2.0
    fire = _lp(rng.standard_normal(n), 250) * 0.6
    pops = np.zeros(n)
    for _ in range(int(dur * 9)):
        a = int(rng.uniform(0, dur) * SR)
        ln = int(rng.uniform(0.004, 0.018) * SR)
        if a + ln < n:
            pops[a:a + ln] += rng.standard_normal(ln) * rng.uniform(0.3, 1.0) * np.exp(-np.arange(ln) / (0.003 * SR))
    clinks = np.zeros(n)
    k = 1.7
    while k < dur - 0.5:
        a = int(k * SR)
        c = sfx_clink(0.5) * 0.25
        clinks[a:a + len(c)] += c[: n - a]
        k += rng.uniform(3.0, 5.0)
    return _norm(wind + fire + _hp(pops, 1200) * 0.8 + clinks, 1.0)


def ambience_rain_lot(dur):
    """Steady light rain on a parking lot + distant passing traffic."""
    t = _t(dur)
    n = len(t)
    rain = _bp(rng.standard_normal(n), 700, 8000) * (0.85 + 0.15 * np.sin(2 * np.pi * 0.2 * t))
    drops = np.zeros(n)
    for _ in range(int(dur * 40)):
        a = int(rng.uniform(0, dur) * SR)
        ln = int(0.01 * SR)
        if a + ln < n:
            drops[a:a + ln] += rng.standard_normal(ln) * np.exp(-np.arange(ln) / (0.0018 * SR)) * rng.uniform(0.2, 0.6)
    traffic = np.zeros(n)
    k = rng.uniform(0.5, 2.5)
    while k < dur:
        ln = int(rng.uniform(2.5, 4.0) * SR)
        a = int(k * SR)
        env = np.sin(np.linspace(0, np.pi, ln)) ** 2
        seg = _lp(rng.standard_normal(ln), 400, 2) * env * rng.uniform(0.6, 1.2)
        b = min(n, a + ln)
        traffic[a:b] += seg[: b - a]
        k += rng.uniform(3.5, 6.0)
    return _norm(rain * 0.3 + _hp(drops, 1800) * 0.5 + traffic * 1.4, 1.0)


def ambience_museum(dur):
    """Big quiet hall: low room tone, distant footsteps with long echo."""
    t = _t(dur)
    n = len(t)
    tone = _lp(rng.standard_normal(n), 220, 4) * 1.2 + np.sin(2 * np.pi * 60 * t) * 0.05
    steps = np.zeros(n)
    k = 0.6
    while k < dur - 0.3:
        a = int(k * SR)
        ln = int(0.05 * SR)
        hit = _bp(rng.standard_normal(ln), 200, 2000) * np.exp(-np.arange(ln) / (0.01 * SR))
        steps[a:a + ln] += hit[: n - a] * 0.5
        k += rng.uniform(0.55, 0.75)
    ir_t = np.arange(int(1.2 * SR)) / SR
    ir = rng.standard_normal(len(ir_t)) * np.exp(-ir_t * 3.5)
    echo = signal.fftconvolve(steps, ir)[:n] * 0.08
    return _norm(tone + steps * 0.4 + echo, 1.0)


def sfx_ding(dur=1.4):
    """Bright 'correct answer' chime."""
    t = _t(dur)
    out = sum(np.sin(2 * np.pi * f * t) * np.exp(-t * d) * g for f, d, g in ((1318.5, 3.0, 1.0), (1975.5, 4.0, 0.5), (2637, 6.0, 0.25)))
    out += np.sin(2 * np.pi * 1760 * np.clip(t - 0.09, 0, None)) * np.exp(-np.clip(t - 0.09, 0, None) * 3.5) * (t > 0.09) * 0.8
    return _norm(out, 0.7)


def ambience_snow(dur):
    """Soft winter wind + faint distant lodge music."""
    t = _t(dur)
    n = len(t)
    gust = np.clip(0.55 + 0.4 * np.sin(2 * np.pi * 0.13 * t) + 0.2 * np.sin(2 * np.pi * 0.41 * t + 1), 0.15, 1.2)
    wind = _lp(_bp(rng.standard_normal(n), 200, 2400), 900, 2) * gust * 1.8
    notes = [523.3, 659.3, 784.0, 659.3, 587.3, 698.5, 880.0, 698.5]
    mus = np.zeros(n)
    for i in range(int(dur / 0.45)):
        a = int(i * 0.45 * SR)
        ln = int(0.4 * SR)
        tt = np.arange(ln) / SR
        nt = np.sin(2 * np.pi * notes[i % len(notes)] * tt) * np.exp(-tt * 5)
        b = min(n, a + ln)
        mus[a:b] += nt[: b - a]
    mus = _lp(mus, 900) * 0.12
    return _norm(wind + mus, 1.0)


def ambience_suburb(dur):
    """Sunny street: bird chirps + a distant lawnmower."""
    t = _t(dur)
    n = len(t)
    mower = (np.sin(2 * np.pi * 95 * t) + 0.5 * np.sign(np.sin(2 * np.pi * 47.5 * t)) * 0.4)
    mower = _lp(mower + rng.standard_normal(n) * 0.4, 600) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.07 * t)) * 0.5
    birds = np.zeros(n)
    k = 0.3
    while k < dur - 0.4:
        for j in range(rng.integers(2, 5)):
            a = int((k + j * 0.09) * SR)
            ln = int(0.07 * SR)
            tt = np.arange(ln) / SR
            f0 = rng.uniform(2800, 4200)
            chirp = np.sin(2 * np.pi * np.cumsum(f0 + 1800 * tt / 0.07) / SR) * np.sin(np.pi * tt / 0.07)
            if a + ln < n:
                birds[a:a + ln] += chirp * 0.5
        k += rng.uniform(0.8, 1.8)
    return _norm(mower + birds, 1.0)


def sfx_roll(dur=1.0):
    """Suitcase wheels rolling over pavement joints."""
    t = _t(dur)
    rumble = _bp(rng.standard_normal(len(t)), 80, 600) * np.sin(np.pi * t / dur)
    clicks = np.zeros(len(t))
    for k in np.arange(0.05, dur, 0.16):
        a = int(k * SR)
        ln = int(0.02 * SR)
        clicks[a:a + ln] += _hp(rng.standard_normal(ln), 800) * np.exp(-np.arange(ln) / (0.004 * SR))
    return _norm(rumble + clicks * 0.6, 0.6)


def sfx_creak(dur=1.3):
    """Heavy door creak: slowly sweeping, rough low squeal + a soft thud."""
    t = _t(dur)
    f = 180 + 160 * np.sin(np.pi * t / dur) + 30 * np.sin(2 * np.pi * 7 * t)
    tone = np.sin(2 * np.pi * np.cumsum(f) / SR)
    rough = 0.6 + 0.4 * np.sign(np.sin(2 * np.pi * 37 * t))
    sq = _bp(tone * rough + rng.standard_normal(len(t)) * 0.15, 150, 2400) * np.sin(np.pi * np.clip(t / (dur * 0.85), 0, 1))
    thud = np.sin(2 * np.pi * 60 * t) * np.exp(-np.clip(t - dur * 0.85, 0, None) * 18) * (t > dur * 0.85)
    return _norm(sq * 0.8 + thud, 0.75)


SFX = {
    "creak": (sfx_creak, 0.5),
    "roll": (sfx_roll, 0.35),
    "ding": (sfx_ding, 0.6),
    "buzz": (sfx_buzz, 0.5),
    "pop": (sfx_pop, 0.35),
    "swoosh": (sfx_swoosh, 0.35),
    "beep": (sfx_beep, 0.4),
    "shutter": (sfx_shutter, 0.45),
    "bell": (sfx_bell, 0.35),
    "clunk": (sfx_clunk, 0.55),
    "crackle": (sfx_crackle, 0.5),
    "hum_on": (sfx_hum_on, 0.4),
    "growl": (sfx_growl, 0.55),
    "bark": (sfx_bark, 0.6),
    "clink": (sfx_clink, 0.4),
    "tick": (sfx_tick, 0.5),
    "tick1": (sfx_tick1, 0.45),
    "thunder": (sfx_thunder, 0.85),
    "whoosh": (sfx_whoosh, 0.35),
    "hit": (sfx_hit, 0.55),
    "glass": (sfx_glass, 0.55),
    "click": (sfx_click, 0.45),
    "static": (sfx_static, 0.35),
    "riser": (sfx_riser, 0.35),
    "end": (sfx_end, 0.6),
}


def sfx_cry(dur=1.5):
    """Short child cry: two 'waah' sobs (gliding voiced tone through vowel formants)."""
    t = _t(dur)
    out = np.zeros(len(t))
    for st, ln, f0 in ((0.0, 0.62, 430), (0.75, 0.7, 470)):
        a, b = int(st * SR), int(min(dur, st + ln) * SR)
        tt = t[a:b] - st
        f = f0 * (1 + 0.18 * np.sin(np.pi * tt / ln)) * (1 + 0.025 * np.sin(2 * np.pi * 6.5 * tt))
        ph = 2 * np.pi * np.cumsum(f) / SR
        v = sum(np.sin(h * ph) / h ** 0.8 for h in range(1, 14))
        env = np.minimum(1, tt / 0.06) * np.minimum(1, (ln - tt) / 0.18)
        out[a:b] += v * env
    out = _bp(out, 700, 1500) * 0.8 + _bp(out, 2200, 3200) * 0.4 + _lp(out, 600) * 0.3
    return _norm(out, 0.5)


SFX["cry"] = (sfx_cry, 0.35)


def sfx_thud(dur=0.5):
    """Short muffled thud (deliberately not a realistic gunshot): low thump through a wall."""
    t = _t(dur)
    body = np.sin(2 * np.pi * np.cumsum(55 + 40 * np.exp(-t * 25)) / SR) * np.exp(-t * 12)
    knock = _lp(rng.standard_normal(len(t)), 400) * np.exp(-t * 40) * 0.5
    return _norm(_lp(body + knock, 500), 0.8)


SFX["thud"] = (sfx_thud, 0.6)


def sfx_chime(dur=1.6):
    """Soft cabin 'seatbelt sign' chime: one gentle bell tone."""
    t = _t(dur)
    out = (np.sin(2 * np.pi * 1046.5 * t) + 0.3 * np.sin(2 * np.pi * 2093 * t) * np.exp(-t * 3)) * np.exp(-t * 2.6)
    return _norm(out * np.minimum(1, t / 0.006), 0.8)


SFX["chime"] = (sfx_chime, 0.35)


def ambience_cabin(dur):
    """Airplane cabin: steady low engine rumble + soft hiss + faint hum."""
    t = _t(dur)
    n = rng.standard_normal(len(t))
    rumble = _lp(np.cumsum(n) * 0.02, 300, 2)
    rumble = rumble - _lp(rumble, 20)
    hiss = _bp(rng.standard_normal(len(t)), 1500, 5000) * 0.08
    hum = (np.sin(2 * np.pi * 118 * t) + 0.4 * np.sin(2 * np.pi * 236 * t)) * 0.06
    return _norm(_norm(rumble, 1) * 0.7 + hiss + hum, 1.0)


# ---------------------------------------------------------------- music
def music_noir(dur, bpm=84):
    """Minor-key mystery bed: drone, slow pad, pizzicato motif, soft heartbeat."""
    t = _t(dur)
    beat = 60.0 / bpm
    bar = beat * 4
    out = np.zeros(len(t))

    # drone
    out += (np.sin(2 * np.pi * _note(38) * t) + 0.5 * np.sin(2 * np.pi * _note(45) * t)) * 0.18
    out += _lp(rng.standard_normal(len(t)), 300) * 0.05

    # pad: Dm - Bb - Gm - A, two bars each
    chords = [(50, 53, 57), (46, 50, 53), (43, 46, 50), (45, 49, 52)]
    pad = np.zeros(len(t))
    seg = 2 * bar
    for i in range(int(dur / seg) + 1):
        chord = chords[i % 4]
        a, b = int(i * seg * SR), int(min(dur, (i + 1) * seg) * SR)
        if a >= len(t):
            break
        tt = t[a:b] - i * seg
        env = np.minimum(1, tt / 0.8) * np.minimum(1, (seg - tt) / 0.8)
        for m in chord:
            for det in (-0.12, 0.12):
                f = _note(m) * 2 ** (det / 12)
                for h, amp in ((1, 1), (2, 0.35), (3, 0.15)):
                    pad[a:b] += np.sin(2 * np.pi * f * h * tt) * amp * env
    out += _lp(pad, 1400) * 0.05

    # pizzicato motif on eighth notes (sparse)
    motif = [62, None, 65, None, 69, 68, None, 65, 62, None, None, 60, 62, None, None, None]
    step = beat / 2
    pl = int(0.6 * SR)
    tp = np.arange(pl) / SR
    for i in range(int(dur / step)):
        m = motif[i % len(motif)]
        if m is None or i < 8:
            continue
        a = int(i * step * SR)
        f = _note(m)
        note = (np.sin(2 * np.pi * f * tp) + 0.3 * np.sin(4 * np.pi * f * tp)) * np.exp(-tp * 9)
        b = min(len(out), a + pl)
        out[a:b] += note[: b - a] * 0.11

    # heartbeat kick on beats 1 and 2-and
    kl = int(0.35 * SR)
    tk = np.arange(kl) / SR
    kick = np.sin(2 * np.pi * np.cumsum(50 + 60 * np.exp(-tk * 30)) / SR) * np.exp(-tk * 9)
    for i in range(int(dur / bar) + 1):
        for off, g in ((0, 0.3), (beat * 0.75, 0.18)):
            a = int((i * bar + off) * SR)
            if a >= len(out):
                continue
            b = min(len(out), a + kl)
            out[a:b] += kick[: b - a] * g

    fade = np.minimum(1, t / 1.0) * np.minimum(1, (dur - t) / 1.5)
    return out * fade


def _pluck(f, dur, decay=7.0, harm=((1, 1.0), (2, 0.25), (4, 0.12))):
    t = np.arange(int(dur * SR)) / SR
    return sum(a * np.sin(2 * np.pi * f * h * t) for h, a in harm) * np.exp(-t * decay) * np.minimum(1, t / 0.004)


def music_playful(dur, bpm=116):
    """Bright, bouncy major-key bed: marimba-ish plucks, round bass, soft claps."""
    n = int(dur * SR)
    out = np.zeros(n + SR)
    beat = 60.0 / bpm
    chords = [(60, 64, 67), (55, 59, 62), (57, 60, 64), (53, 57, 60)]  # C G Am F
    mel = [72, 76, 79, 76, 74, 71, 74, 79, 72, 76, 81, 76, 77, 76, 74, 72]
    r = np.random.default_rng(3)
    for i in range(int(dur / (beat / 2)) + 1):
        a = int(i * beat / 2 * SR)
        if a >= n:
            break
        ch = chords[(i // 8) % 4]
        note = mel[i % 16]
        if i % 16 in (3, 11):
            note = None
        if note:
            x = _pluck(_note(note), 0.4, 9) * 0.16
            out[a:a + len(x)] += x
        if i % 2 == 0:  # bass on beats
            x = _pluck(_note(ch[0] - 24), 0.45, 5, ((1, 1.0), (2, 0.3))) * 0.3
            out[a:a + len(x)] += x
        if i % 4 == 2:  # off-beat chord stab
            for m in ch:
                x = _pluck(_note(m), 0.25, 14) * 0.06
                out[a:a + len(x)] += x
        if i % 4 == 2 or i % 8 == 6:  # clap
            cl = int(0.12 * SR)
            x = _bp(r.standard_normal(cl), 900, 3500) * np.exp(-np.arange(cl) / SR * 35) * 0.12
            out[a:a + cl] += x
        hl = int(0.04 * SR)  # hat on every eighth
        out[a:a + hl] += _hp(r.standard_normal(hl), 6000) * np.exp(-np.arange(hl) / SR * 90) * 0.04
    return out[:n]


def music_piano(dur, bpm=66):
    """Soft, sad piano: slow broken chords (Am F C G) with a gentle top note."""
    n = int(dur * SR)
    out = np.zeros(n + 4 * SR)
    beat = 60.0 / bpm
    chords = [(45, 57, 60, 64), (41, 57, 60, 65), (48, 55, 60, 64), (43, 55, 59, 62)]
    top = [76, 77, 76, 74]
    harm = ((1, 1.0), (2, 0.45), (3, 0.18), (4, 0.08), (5, 0.04))
    for bar in range(int(dur / (4 * beat)) + 1):
        ch = chords[bar % 4]
        for k, m in enumerate(ch + (ch[2],)):
            a = int((bar * 4 * beat + k * beat * 0.75) * SR)
            if a >= n:
                break
            x = _pluck(_note(m), 3.0, 1.6, harm) * (0.22 if k == 0 else 0.13)
            out[a:a + len(x)] += x
        a = int((bar * 4 * beat + 2 * beat) * SR)
        if a < n:
            x = _pluck(_note(top[bar % 4]), 3.0, 1.4, harm) * 0.12
            out[a:a + len(x)] += x
    return _lp(out[:n], 3500)


def music_musicbox(dur, start_gap=0.34, slow=0.16):
    """Soft music box (original tune): bell-like plucks that slow down (ritardando) and stop at dur."""
    n = int(dur * SR)
    out = np.zeros(n + 4 * SR)
    tune = [76, 79, 84, 79, 81, 79, 76, 74, 76, 72, 74, 76, 79, 77, 76, 74]
    harm = ((1, 1.0), (2, 0.18), (3.0, 0.06), (5.4, 0.05))
    t, k, gap = 0.05, 0, start_gap
    while t < dur - 0.25:
        x = _pluck(_note(tune[k % len(tune)]), 2.5, 2.6, harm) * 0.25
        a = int(t * SR)
        out[a:a + len(x)] += x
        if k % 4 == 0:  # soft low note under each bar
            y = _pluck(_note(tune[k % len(tune)] - 24), 2.5, 2.2, harm) * 0.12
            out[a:a + len(y)] += y
        k += 1
        gap *= 1 + slow
        t += gap
    return _hp(out[:n], 180)


def music_wedding(dur, bpm=96):
    """Soft original wedding waltz (3/4): warm bass on 1, light chords on 2 and 3, a bell melody on top."""
    n = int(dur * SR)
    out = np.zeros(n + 4 * SR)
    beat = 60.0 / bpm
    prog = [(48, (60, 64, 67)), (53, (60, 65, 69)), (55, (59, 62, 67)), (48, (60, 64, 67))]
    mel = [(76, 0), (79, 1), (77, 2), (76, 0), (74, 0), (72, 2), (74, 0), (79, 0), (76, 0), (72, 0), (74, 1), (72, 2)]
    harm = ((1, 1.0), (2, 0.3), (3, 0.1), (4, 0.05))
    bars = int(dur / (3 * beat)) + 1
    for b in range(bars):
        root, ch = prog[b % 4]
        t0 = b * 3 * beat
        for k in range(3):
            a = int((t0 + k * beat) * SR)
            if a >= n:
                break
            if k == 0:
                x = _pluck(_note(root), 2.0, 2.4, harm) * 0.3
            else:
                x = sum(_pluck(_note(m), 1.2, 4.0, harm) for m in ch) * 0.08
            out[a:a + len(x)] += x
        m, off = mel[b * 1 % len(mel)]
        for j, (mm, oo) in enumerate((mel[(2 * b) % len(mel)], mel[(2 * b + 1) % len(mel)])):
            a = int((t0 + (0 if j == 0 else 1.5) * beat) * SR)
            if a < n:
                x = _pluck(_note(mm), 2.0, 2.2, ((1, 1.0), (2, 0.15), (3.0, 0.05))) * 0.16
                out[a:a + len(x)] += x
    return _lp(out[:n], 5000)


def sfx_kaching(dur=1.3):
    """Cash register: short mechanical clack, then a bright bell 'ching' and a little coin rattle."""
    t = _t(dur)
    clack = _bp(rng.standard_normal(len(t)), 1500, 5000) * np.exp(-t * 90) * 0.9
    tb = np.clip(t - 0.09, 0, None)
    ring = sum(np.sin(2 * np.pi * f * tb) * g for f, g in ((2637, 1.0), (3520, 0.6), (4186, 0.35), (5274, 0.2)))
    ring = ring * np.exp(-tb * 4.5) * (t >= 0.09)
    coins = np.zeros(len(t))
    for k in range(6):
        a = int((0.12 + k * 0.045 + rng.uniform(0, 0.02)) * SR)
        m = int(0.03 * SR)
        if a + m < len(t):
            coins[a:a + m] += np.sin(2 * np.pi * rng.uniform(4000, 6500) * t[:m]) * np.exp(-t[:m] * 120) * 0.35
    return _norm(clack + ring + coins, 0.9)


SFX["kaching"] = (sfx_kaching, 0.45)


def sfx_ac(dur=1.8):
    """Car AC switching on: soft fan click, then a cool airy blow that swells and settles."""
    t = _t(dur)
    air = _bp(rng.standard_normal(len(t)), 500, 3500) * np.minimum(1, t / 0.35) * np.exp(-np.clip(t - 1.0, 0, None) * 2.5)
    click = _hp(rng.standard_normal(len(t)), 2000) * np.exp(-t * 120) * 0.6
    return _norm(air + click, 0.8)


SFX["ac"] = (sfx_ac, 0.4)


def sfx_poof(dur=0.6):
    """Soft cushion 'poof': a low, muffled puff of air."""
    t = _t(dur)
    puff = _lp(rng.standard_normal(len(t)), 700) * np.minimum(1, t / 0.02) * np.exp(-t * 9)
    thump = np.sin(2 * np.pi * np.cumsum(90 + 60 * np.exp(-t * 30)) / SR) * np.exp(-t * 14) * 0.6
    return _norm(puff + thump, 0.8)


def sfx_sting(dur=1.4):
    """Surprised 'whoa' music sting: a quick upward run into a bright held major chord."""
    n = int(dur * SR)
    out = np.zeros(n + SR)
    for k, m in enumerate((60, 64, 67, 72)):
        x = _pluck(_note(m), 0.4, 6.0, ((1, 1.0), (2, 0.3))) * 0.5
        a = int(k * 0.05 * SR)
        out[a:a + len(x)] += x
    t = _t(dur - 0.2)
    chord = sum(np.sin(2 * np.pi * _note(m) * t * (1 + 0.004 * np.sin(2 * np.pi * 5 * t))) for m in (72, 76, 79, 84))
    a = int(0.2 * SR)
    out[a:a + len(t)] += chord * np.minimum(1, t / 0.03) * np.exp(-t * 2.2) * 0.35
    return _norm(out[:n], 0.85)


def sfx_ring(dur=1.6):
    """Phone ringing: two short warbling rings."""
    t = _t(dur)
    tone = (np.sin(2 * np.pi * 440 * t) + np.sin(2 * np.pi * 480 * t)) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 20 * t)))
    gate = ((t % 0.8) < 0.5).astype(float)
    return _norm(_lp(tone * gate, 3000), 0.7)


def sfx_scratch(dur=0.45):
    """Record scratch: a noisy back-and-forth pitch sweep."""
    t = _t(dur)
    f = 300 + 1800 * np.abs(np.sin(2 * np.pi * 2.2 * t))
    tone = np.sin(2 * np.pi * np.cumsum(f) / SR)
    noise = _bp(rng.standard_normal(len(t)), 800, 5000)
    return _norm((tone * 0.6 + noise * 0.8) * np.exp(-t * 3.5) * np.minimum(1, t / 0.01), 0.9)


SFX["poof"] = (sfx_poof, 0.5)
SFX["sting"] = (sfx_sting, 0.4)
SFX["ring"] = (sfx_ring, 0.35)
SFX["scratch"] = (sfx_scratch, 0.6)



def sfx_slam(dur=0.6):
    """Car door slam: low body thump + latch click."""
    t = _t(dur)
    body = np.sin(2 * np.pi * np.cumsum(60 + 70 * np.exp(-t * 35)) / SR) * np.exp(-t * 14)
    knock = _lp(rng.standard_normal(len(t)), 900) * np.exp(-t * 30) * 0.7
    latch = _hp(rng.standard_normal(len(t)), 2500) * (np.exp(-np.clip(t - 0.03, 0, None) * 150) * (t > 0.03)) * 0.5
    return _norm(body + knock + latch, 0.9)


def sfx_crunch(dur=0.35):
    """Crunchy fry bite: three quick bursts of bright filtered noise."""
    t = _t(dur)
    out = np.zeros(len(t))
    for st, g in ((0.0, 1.0), (0.06, 0.7), (0.13, 0.5)):
        e = np.exp(-np.clip(t - st, 0, None) * 45) * (t >= st)
        out += _bp(rng.standard_normal(len(t)), 1500, 7000) * e * g
    return _norm(out, 0.8)


def ambience_city(dur):
    """Busy daytime street: traffic hum, passing cars, a far-off horn."""
    t = _t(dur)
    n = len(t)
    hum = _lp(rng.standard_normal(n), 300) * (0.7 + 0.3 * np.sin(2 * np.pi * 0.05 * t))
    cars = np.zeros(n)
    k = 0.5
    while k < dur - 1.0:
        a, ln = int(k * SR), int(2.2 * SR)
        tt = np.arange(ln) / SR
        whoosh = _bp(rng.standard_normal(ln), 200, 1800) * np.exp(-((tt - 1.1) / 0.45) ** 2)
        b = min(n, a + ln)
        cars[a:b] += whoosh[: b - a] * 0.8
        k += rng.uniform(1.6, 3.2)
    horn = np.zeros(n)
    a = int(min(6.5, dur * 0.4) * SR)
    ln = int(0.35 * SR)
    tt = np.arange(ln) / SR
    h = (np.sign(np.sin(2 * np.pi * 400 * tt)) + np.sign(np.sin(2 * np.pi * 500 * tt))) * np.sin(np.pi * tt / 0.35) * 0.12
    if a + ln < n:
        horn[a:a + ln] = _lp(h, 2000)
    return _norm(hum + cars + horn, 1.0)


SFX["slam"] = (sfx_slam, 0.6)
SFX["crunch"] = (sfx_crunch, 0.45)


def sfx_hydraulic(dur=1.6):
    """Truck hydraulic lift: rising whine over a pump hum."""
    t = _t(dur)
    f = 180 + 260 * (t / dur)
    whine = np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.4 * np.sin(2 * np.pi * np.cumsum(2 * f) / SR)
    pump = _lp(rng.standard_normal(len(t)), 250) * (0.6 + 0.4 * np.sin(2 * np.pi * 9 * t))
    env = np.minimum(1, t / 0.2) * np.minimum(1, (dur - t) / 0.3)
    return _norm((whine * 0.5 + pump) * env, 0.7)


def sfx_crash(dur=1.8):
    """Huge junk crash: a low slam, then many wood/cardboard clatters settling."""
    t = _t(dur)
    n = len(t)
    slam = _lp(rng.standard_normal(n), 300) * np.exp(-t * 4) + np.sin(2 * np.pi * np.cumsum(50 + 60 * np.exp(-t * 20)) / SR) * np.exp(-t * 6)
    clat = np.zeros(n)
    for _ in range(40):
        st = rng.uniform(0, dur * 0.8) ** 1.3 / (dur * 0.8) ** 0.3
        a = int(st * SR)
        ln = int(0.08 * SR)
        tt = np.arange(ln) / SR
        f0 = rng.uniform(300, 1400)
        k = (np.sin(2 * np.pi * f0 * tt) + _bp(rng.standard_normal(ln), 600, 4000)) * np.exp(-tt * 60) * rng.uniform(0.3, 1.0) * np.exp(-st * 1.5)
        if a + ln < n:
            clat[a:a + ln] += k
    return _norm(slam + clat * 0.7, 0.95)


def sfx_decline(dur=0.7):
    """Card declined: two low descending beeps."""
    t = _t(dur)
    out = np.zeros(len(t))
    for st, f in ((0.0, 520), (0.26, 390)):
        on = (t >= st) & (t < st + 0.2)
        out += np.sign(np.sin(2 * np.pi * f * t)) * on * 0.5
    return _norm(_lp(out, 2500), 0.6)


SFX["hydraulic"] = (sfx_hydraulic, 0.35)
SFX["crash"] = (sfx_crash, 0.7)
SFX["decline"] = (sfx_decline, 0.4)


def sfx_gasp(dur=0.6):
    """Small crowd-free gasp: a quick breathy inhale (rising band-passed noise)."""
    t = _t(dur)
    noise = rng.standard_normal(len(t))
    lo = _bp(noise, 500, 1800) * (t / dur)
    hi = _bp(noise, 1800, 5000) * (t / dur) ** 2 * 0.6
    env = np.minimum(1, t / 0.25) * np.exp(-np.clip(t - 0.35, 0, None) * 18)
    return _norm((lo + hi) * env, 0.6)


SFX["gasp"] = (sfx_gasp, 0.4)

def music_sections(total, sections):
    """[{"track": "playful"|"piano"|"noir"|"musicbox"|"drone", "from": s, "to": s}] -> one bed; gaps are silence."""
    makers = {"playful": music_playful, "piano": music_piano, "noir": music_noir,
              "musicbox": music_musicbox, "drone": music_drone, "wedding": music_wedding}
    bed = np.zeros(int(total * SR))
    for sec in sections:
        a, b = int(sec["from"] * SR), int(min(total, sec.get("to", total)) * SR)
        x = _norm(makers[sec["track"]](max((b - a) / SR, 0.1) + 0.01), 0.5)[: b - a] * sec.get("gain", 1.0)
        fi, fo = int(sec.get("fade_in", 0.03) * SR), int(sec.get("fade_out", 0.12) * SR)
        x[:fi] *= np.linspace(0, 1, fi)
        x[-fo:] *= np.linspace(1, 0, fo)
        bed[a:a + len(x)] += x
    return bed


def resample(x, sr):
    if sr == SR:
        return x.astype(np.float64)
    from math import gcd
    g = gcd(SR, sr)
    return signal.resample_poly(x, SR // g, sr // g)


def make_babble(clips, total, seed=11):
    """Crowd murmur from TTS sentences: overlapped, muffled and smeared so no words are clear."""
    r = np.random.default_rng(seed)
    n = int(total * SR)
    out = np.zeros(n)
    pos = 0.0
    k = 0
    while pos < total:  # keep 3 overlapping talkers going for the whole video
        for lane in range(3):
            x, sr = clips[(k + lane) % len(clips)]
            y = resample(x, sr) * r.uniform(0.5, 1.0)
            a = int((pos + r.uniform(0, 1.2)) * SR) - int(r.uniform(0, 0.8) * len(y))
            a = max(a, 0)
            b = min(n, a + len(y))
            if b > a:
                out[a:b] += y[: b - a]
        pos += 1.6
        k += 3
    out = _lp(out, 1300, 4)
    out = _hp(out, 180)
    ir_t = np.arange(int(0.25 * SR)) / SR
    ir = r.standard_normal(len(ir_t)) * np.exp(-ir_t * 14)
    out = signal.fftconvolve(out, ir)[:n]
    return _norm(out, 1.0)


def mix(total, voice_clips, sfx_events, music="noir", music_volume=0.8, ambience=None, fades=True,
        babble=None, babble_volume=0.05, ambience_volume=0.16, drone_mute=None, extra=None, sections=None, silence=None):
    """voice_clips: [(start_s, samples, sr)]; sfx_events: [(start_s, name)]. Returns stereo float32."""
    n = int(total * SR)
    voice = np.zeros(n)
    for start, x, sr in voice_clips:
        y = _norm(resample(x, sr), 0.9)  # level-match different voices
        a = int(start * SR)
        b = min(n, a + len(y))
        voice[a:b] += y[: b - a]
    voice = _norm(voice, 0.9)

    fx = np.zeros(n)
    for start, name in sfx_events:
        fn, gain = SFX[name]
        y = fn()
        a = int(start * SR)
        if a >= n:
            continue
        b = min(n, a + len(y))
        fx[a:b] += y[: b - a] * gain

    env = _lp(np.abs(voice), 8)
    env = np.clip(env / (np.max(env) or 1) * 4, 0, 1)
    bed = np.zeros(n)
    if sections:
        bed[:] = music_sections(total, sections)
        bed *= 1 - 0.35 * env
    elif music == "drone":
        bed[:] = _norm(music_drone(total, mute=drone_mute), 0.5)[:n]
        bed *= 1 - 0.45 * env
    elif music:
        m = music_noir(total + 0.5)
        if not fades:  # looping video: no fade-in/out, just a tiny edge ramp
            m = music_noir(total + 3.0)[int(1.5 * SR):]
        bed[:] = _norm(m, 0.5)[:n]
        bed *= 1 - 0.35 * env
    amb = np.zeros(n)
    if ambience == "rain_train":
        amb = ambience_rain_train(total) * ambience_volume * (1 - 0.3 * env)
    elif ambience == "city":
        amb = ambience_city(total) * ambience_volume * (1 - 0.3 * env)
    elif ambience == "suburb":
        amb = ambience_suburb(total) * ambience_volume * (1 - 0.3 * env)
    elif ambience == "snow":
        amb = ambience_snow(total) * ambience_volume * (1 - 0.3 * env)
    elif ambience == "museum":
        amb = ambience_museum(total) * ambience_volume * (1 - 0.3 * env)
    elif ambience == "rain_lot":
        amb = ambience_rain_lot(total) * ambience_volume * (1 - 0.3 * env)
    elif ambience == "lodge":
        amb = ambience_lodge(total) * ambience_volume * (1 - 0.3 * env)
    elif ambience == "cabin":
        amb = ambience_cabin(total) * ambience_volume * (1 - 0.3 * env)
    elif ambience == "station_cold":
        amb = ambience_station_cold(total) * ambience_volume * (1 - 0.3 * env)

    if extra is not None:  # pre-built tracks (e.g. a heartbeat) mixed in as-is
        amb = amb + extra[:n]
    if babble is not None:
        amb = amb + babble[:n] * babble_volume * (1 - 0.4 * env)
    if silence:  # [[from, to], ...]: music, ambience and chatter drop out (sfx + voice stay)
        gate = np.ones(n)
        r = int(0.03 * SR)
        for a_s, b_s in silence:
            a, b = int(a_s * SR), min(n, int(b_s * SR))
            gate[a:b] = 0
            gate[max(0, a - r):a] = np.minimum(gate[max(0, a - r):a], np.linspace(1, 0, a - max(0, a - r)))
            gate[b:min(n, b + r * 4)] = np.minimum(gate[b:min(n, b + r * 4)], np.linspace(0, 1, min(n, b + r * 4) - b))
        bed = bed * gate
        amb = amb * gate
    mono = voice + fx + bed * music_volume + amb
    left = mono + 0.04 * np.roll(bed, 480) + 0.03 * np.roll(amb, 240)
    right = mono + 0.04 * np.roll(bed, -480) - 0.03 * np.roll(amb, 240)
    st = np.stack([left, right], axis=1)
    if not fades:
        edge = int(0.01 * SR)
        st[:edge] *= np.linspace(0, 1, edge)[:, None]
        st[-edge:] *= np.linspace(1, 0, edge)[:, None]
    return (_norm(st, 0.95)).astype(np.float32)
