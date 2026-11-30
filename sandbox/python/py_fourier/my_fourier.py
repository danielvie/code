import marimo

__generated_with = "0.26.0"
app = marimo.App()


@app.cell
def _():
    import marimo as mo
    import numpy as np
    import matplotlib.pyplot as plt

    return mo, np, plt


@app.cell
def _(mo):
    N = mo.ui.slider(1, 50, step=1, show_value=True)
    return (N,)


@app.cell
def _(np, plt):
    def build_grid(n=512):
        return np.linspace(0, 2*np.pi, n, endpoint=False)

    def build_target(xs):
        target  = np.ones_like(xs)*4.3
        slope   = 0.1

        target += (1 + np.tanh((xs - 1)/slope))
        target += (1 - np.tanh((xs - 1.5)/slope))
        target += (1 + np.tanh((xs - 2.5)/slope))
        target += (1 - np.tanh((xs - 2.8)/slope))
        target += (1 - np.tanh((xs - 2.8)/slope))
        target += (1 + np.tanh((xs - 2.5)))
    
        return target

    xs = build_grid()
    target = build_target(xs)

    plt.plot(xs, target)
    return target, xs


@app.cell
def _(N, mo, np, plt, target, xs):
    def compute_wave(target, xs, k, fun):
        # probe
        probe = fun(k*xs)

        # weight
        weight = np.dot(target, probe)/np.dot(probe, probe)

        # wave
        wave = weight*probe

        return wave

    def compute_match(target, approx):
        # centered signal
        centered = target - target.mean()
        sig_sq   = np.dot(centered, centered)

        # error
        err = target - approx
        err_sq = np.dot(err, err)

        # percentage
        return max(0.0, (1.0 - err_sq/sig_sq)*100.0)

    # dc signal
    W = [compute_wave(target, xs, 0, np.cos)]

    # waves
    for k in range(1, N.value+1):
        W.append(compute_wave(target, xs, k, np.cos))
        W.append(compute_wave(target, xs, k, np.sin))

    # compute approx
    approx = np.sum(W, 0)

    fig, ax = plt.subplots(1, 1)

    ax.plot(xs, target)
    ax.plot(xs, approx)
    ax.set_title(f"match: {compute_match(target, approx):.2f}%")

    mo.hstack([ax, N])


if __name__ == "__main__":
    app.run()
