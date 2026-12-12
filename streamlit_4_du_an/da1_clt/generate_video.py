from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, FFMpegWriter

try:
    import imageio_ffmpeg
    plt.rcParams["animation.ffmpeg_path"] = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    pass

OUTPUT_PATH = Path(__file__).resolve().parent / "clt_simulation.mp4"
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)

rng = np.random.default_rng(42)
MU, SIGMA = 1.0, 1.0
NUM_TRIALS = 5000
SAMPLE_SIZES = list(range(1, 31)) + [35, 40, 45, 50]

fig, ax = plt.subplots(figsize=(8, 4.5), dpi=120)

def update(frame_idx):
    ax.clear()
    n = SAMPLE_SIZES[frame_idx]

    samples = rng.exponential(scale=MU, size=(NUM_TRIALS, n))
    sample_means = samples.mean(axis=1)

    ax.hist(
        sample_means,
        bins=40,
        density=True,
        alpha=0.7,
        color="#0b79d0",
        edgecolor="white",
        label="Histogram trung bình mẫu",
    )

    x = np.linspace(0, 3.0, 300)
    se = SIGMA / np.sqrt(n)
    normal_pdf = (1 / (se * np.sqrt(2 * np.pi))) * np.exp(-0.5 * ((x - MU) / se) ** 2)
    ax.plot(x, normal_pdf, color="#e11d48", linewidth=2.2, label="Phân phối chuẩn lý thuyết")

    ax.set_xlim(0, 3.0)
    ax.set_ylim(0, 3.2)
    ax.set_title(f"Mô phỏng Định lí Giới hạn Trung tâm (n = {n})", fontsize=13, fontweight="bold")
    ax.set_xlabel("Giá trị trung bình mẫu")
    ax.set_ylabel("Mật độ xác suất")
    ax.legend(loc="upper right")
    ax.grid(alpha=0.25)

anim = FuncAnimation(fig, update, frames=len(SAMPLE_SIZES), interval=350)

writer = FFMpegWriter(
    fps=3,
    codec="libx264",
    extra_args=["-pix_fmt", "yuv420p"],
)
anim.save(str(OUTPUT_PATH), writer=writer)
plt.close(fig)
print(f"Đã tạo video thành công tại: {OUTPUT_PATH.resolve()}")
