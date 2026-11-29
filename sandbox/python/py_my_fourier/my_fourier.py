import marimo

__generated_with = "0.26.0"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo
    import matplotlib.pyplot as plt

    import numpy as np

    return mo, np, plt


@app.cell
def _(np):
    def make_grid(n=512):
        return np.linspace(0, 2*np.pi, n, endpoint=False)

    def build_target(xs):
        rise = 0.5 * (1 + np.tanh((xs - 0.22 * np.pi) / 0.11))
        fall = 0.5 * (1 - np.tanh((xs - 1.02 * np.pi) / 0.11))
        return -0.34 + 1.18 * (rise * fall)

    return build_target, make_grid


@app.cell
def _():
    def match_percent(target, approx):
        # sqaured error between target and our current sum
        err_sq = sum((target-approx)**2)

        # total energy of the target signal
        sig_sq = sum(target**2)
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
    # 1. build a unit-amplitude test wave with k full cycles
    probe = basis_fn(k*xs)

    # 2. multiply target by the probe at every sample point
    product = target*probe

    # 3. average the product and double it to get the amplitude
    weight = 2.0*(sum(product) / len(target))

    # 4. scale the probe by that amplitude
    # wave = [weight*p for p in probe]
    wave = probe*weight
    return wave


@app.cell
def _(mo):
    N = mo.ui.slider(1,35,step=1, show_value=True)
    return (N,)


@app.cell
def _(N, dc_wave, match_percent, mo, np, plt, target, xs):
    W = [dc_wave]

    def compute_step(k, W=None):
        # cosine
        c_wave = compute_wave(target, xs, k, np.cos)

        # sin
        s_wave = compute_wave(target, xs, k, np.sin)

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


@app.cell
def _(np):
    np.sin(1)*np.cos(2) + np.cos(1)*np.sin(2)


if __name__ == "__main__":
    app.run()
