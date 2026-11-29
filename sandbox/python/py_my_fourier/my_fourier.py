import marimo

__generated_with = "0.26.0"
app = marimo.App(width="medium")


@app.cell
def _():
    import math
    import matplotlib.pyplot as plt

    import marimo as mo
    import numpy as np

    return math, mo, np, plt


@app.cell
def _(math):
    def make_grid(n=512):
        return [2 * math.pi * i/n for i in range(n)]

    def build_target(xs):
        target = []
        for x in xs:
            rise = 0.5 * (1 + math.tanh((x - 0.22 * math.pi) / 0.11))
            fall = 0.5 * (1 - math.tanh((x - 1.02 * math.pi) / 0.11))
            y = -0.34 + 1.18 * (rise * fall)
            target.append(y)
        return target

    return build_target, make_grid


@app.cell
def _():
    def match_percent(target, approx):
        # sqaured error between target and our current sum
        err_sq = sum((t-a)**2 for t, a in zip(target, approx))

        # total energy of the target signal
        sig_sq = sum(t**2 for t in target)
        return max(0.0, (1.0 - err_sq/sig_sq)*100.0)

    def compute_dc(target):
        weight = sum(target)/len(target)
        wave = [weight] * len(target)
        return weight, wave

    return compute_dc, match_percent


@app.cell
def _(build_target, compute_dc, make_grid, match_percent):
    xs = make_grid(512)
    target = build_target(xs)

    running_sum = [0.0]*len(target)

    # start with DC
    dc_weight, dc_wave = compute_dc(target)
    running_sum = [s + w for s, w in zip(running_sum, dc_wave)]
    print(f"Step 0 (DC): weight = {dc_weight:+.4f}, match = {match_percent(target, running_sum):.1f}")
    return dc_wave, target, xs


@app.function
def compute_wave(target, xs, k, basis_fn):
    # 1. build a unit-amplitude test wve with k full cycles
    probe = [basis_fn(k*x) for x in xs]

    # 2. multiply target by the probe at every sample point
    product = [t*p for t, p in zip(target, probe)]

    # 3. average the product and double it to get the amplitude
    weight = 2.0*(sum(product) / len(target))

    # 4. scale the probe by that amplitude
    wave = [weight*p for p in probe]
    return weight, wave


@app.cell
def _(mo):
    N = mo.ui.slider(1,35,step=1, show_value=True)
    return (N,)


@app.cell
def _(N, dc_wave, match_percent, math, mo, np, plt, target, xs):
    W = [dc_wave]

    def compute_step(k, W=[]):
        # cosine
        c_weight, c_wave = compute_wave(target, xs, k, math.cos)

        # sin
        s_weight, s_wave = compute_wave(target, xs, k, math.sin)

        W.append(c_wave)
        W.append(s_wave)

    for i in range(1,N.value+1):
        compute_step(i, W)

    approx = np.sum(W, 0)

    fig, ax = plt.subplots()
    ax.plot(xs, target, label='target')
    ax.plot(xs, approx, label='approx')
    ax.set_title(f'match: {match_percent(target, approx):.2f}%')
    ax.legend()

    mo.hstack([fig, N], align='center', justify='start', gap=2)


if __name__ == "__main__":
    app.run()
