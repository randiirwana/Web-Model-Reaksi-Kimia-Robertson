import time

import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

import streamlit as st


def robertson(t, y):
    """
    Model Reaksi Kimia Robertson (STIFF ODE)
    y[0] = konsentrasi y1
    y[1] = konsentrasi y2
    y[2] = konsentrasi y3
    """
    y1, y2, y3 = y

    dy1 = -0.04 * y1 + 1e4 * y2 * y3
    dy2 = 0.04 * y1 - 1e4 * y2 * y3 - 3e7 * y2**2
    dy3 = 3e7 * y2**2

    return [dy1, dy2, dy3]


def euler_explicit(f, t0, y0, h, n):
    t = t0
    y = np.array(y0, dtype=float)
    res = [y.copy()]
    ts = [t]

    for _ in range(n):
        y = y + h * np.array(f(t, y))
        t += h
        res.append(y.copy())
        ts.append(t)

    return np.array(ts), np.array(res)


def solve_with_scipy(method, t_span, y0):
    start = time.time()
    sol = solve_ivp(
        robertson,
        t_span,
        y0,
        method=method,
    )
    end = time.time()
    return sol, end - start


def main():
    st.set_page_config(page_title="Model Robertson – ODE Stiff", layout="wide")

    st.title("Simulasi Model Robertson (Stiff ODE)")
    st.markdown(
        """
        Aplikasi ini mensimulasikan **model reaksi kimia Robertson**, contoh klasik
        persamaan diferensial kaku (stiff ODE).

        Anda dapat memilih metode numerik dan parameter waktu untuk melihat perilaku solusi.
        """
    )

    with st.sidebar:
        st.header("Pengaturan Simulasi")

        t_end = st.slider("Waktu akhir \\(t_{end}\\)", 1.0, 1000.0, 100.0, step=1.0)
        y1_0 = st.number_input("y1(0)", value=1.0)
        y2_0 = st.number_input("y2(0)", value=0.0)
        y3_0 = st.number_input("y3(0)", value=0.0)

        metode = st.selectbox(
            "Metode numerik",
            (
                "Euler Eksplisit (demo, bisa gagal)",
                "RK45 (solve_ivp)",
                "Radau (solve_ivp, stiff)",
            ),
        )

        if "Euler" in metode:
            h = st.number_input("Langkah waktu (h) untuk Euler", value=0.001, min_value=1e-6, format="%.6f")
        else:
            h = None

        jalankan = st.button("Jalankan Simulasi")

    y0 = [y1_0, y2_0, y3_0]
    t_span = (0.0, t_end)

    col_plot, col_info = st.columns([2, 1])

    if jalankan:
        if "Euler" in metode:
            n_steps = int((t_span[1] - t_span[0]) / h)
            with st.spinner("Menghitung dengan Euler eksplisit..."):
                start = time.time()
                t_vals, y_vals = euler_explicit(robertson, t_span[0], y0, h, n_steps)
                elapsed = time.time() - start

            with col_plot:
                fig, ax = plt.subplots(figsize=(8, 4))
                ax.plot(t_vals, y_vals[:, 0], label="y1")
                ax.plot(t_vals, y_vals[:, 1], label="y2")
                ax.plot(t_vals, y_vals[:, 2], label="y3")
                ax.set_title("Euler Eksplisit – Robertson")
                ax.set_xlabel("t")
                ax.legend()
                st.pyplot(fig)

            with col_info:
                st.subheader("Informasi Numerik")
                st.write("**Metode:** Euler Eksplisit")
                st.write(f"**Jumlah langkah:** {n_steps}")
                st.write(f"**Waktu komputasi:** {elapsed:.4f} detik")
                st.warning(
                    "Euler eksplisit sering **gagal / tidak stabil** untuk masalah kaku. "
                    "Perhatikan jika solusi meledak atau menjadi tidak masuk akal."
                )
        else:
            method_name = "RK45" if "RK45" in metode else "Radau"
            with st.spinner(f"Menghitung dengan {method_name}..."):
                sol, elapsed = solve_with_scipy(method_name, t_span, y0)

            with col_plot:
                fig, ax = plt.subplots(figsize=(8, 4))
                ax.plot(sol.t, sol.y[0], label="y1")
                ax.plot(sol.t, sol.y[1], label="y2")
                ax.plot(sol.t, sol.y[2], label="y3")
                ax.set_title(f"Solusi Robertson dengan {method_name}")
                ax.set_xlabel("t")
                ax.legend()
                st.pyplot(fig)

            with col_info:
                st.subheader("Informasi Numerik")
                st.write(f"**Metode:** {method_name}")
                st.write(f"**Status:** {sol.message}")
                st.write(f"**Jumlah evaluasi fungsi (nfev):** {sol.nfev}")
                st.write(f"**Waktu komputasi:** {elapsed:.4f} detik")

                if not sol.success:
                    st.error(
                        "Solver tidak berhasil mencapai akhir interval integrasi. "
                        "Coba ubah parameter atau gunakan metode lain."
                    )
                elif method_name == "Radau":
                    st.info(
                        "Radau adalah solver khusus untuk masalah kaku (stiff) "
                        "dan biasanya jauh lebih efisien dibanding RK45 untuk model Robertson."
                    )

    else:
        col_plot.info("Klik **Jalankan Simulasi** di sidebar untuk memulai.")
        col_info.info("Pengaturan dapat diubah di sidebar.")


if __name__ == "__main__":
    main()


