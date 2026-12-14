import matplotlib.pyplot as plt


def plot_stacked_combo(
    ax1,
    df,
    x_col: str,
    x_label: str,
    title_text: str,
    bar_width: float = 0.56,
    rotate_x: int = 0,
    rate_fmt: str = "{:.1f}%",
    sort_by_total: bool = True,
):
    """Draw a stacked reservation bar chart with a dual-axis cancellation rate line."""
    df_plot = (
        df.sort_values("total_reservations", ascending=False).reset_index(drop=True)
        if sort_by_total
        else df.reset_index(drop=True)
    )
    df_plot["canceled"] = (
        df_plot["total_reservations"] * df_plot["cancellation_rate"] / 100
    ).round()
    df_plot["not_canceled"] = df_plot["total_reservations"] - df_plot["canceled"]

    x_pos = range(len(df_plot))
    y_max = df_plot["total_reservations"].max()
    ax1_top = y_max * 1.26
    ax2_top = 115

    # Stacked Bar
    ax1.bar(
        x_pos, df_plot["not_canceled"],
        width=bar_width, color="#94A3B8", alpha=0.65, label="Not Canceled",
    )
    ax1.bar(
        x_pos, df_plot["canceled"], bottom=df_plot["not_canceled"],
        width=bar_width, color="#FDA4AF", alpha=0.85, label="Canceled",
    )

    for x, total, canc in zip(x_pos, df_plot["total_reservations"], df_plot["canceled"]):
        ax1.annotate(
            f"{total:,.0f}", (x, total),
            textcoords="offset points", xytext=(0, 12),
            ha="center", va="bottom", fontsize=8, color="#334155", fontweight="bold",
        )
        ax1.annotate(
            f"({canc:,.0f})", (x, total),
            textcoords="offset points", xytext=(0, 2),
            ha="center", va="bottom", fontsize=7.2, color="#BE123C", fontweight="semibold",
        )

    ax1.set_xticks(list(x_pos))
    ax1.set_xticklabels(
        df_plot[x_col],
        rotation=rotate_x,
        ha="right" if rotate_x > 0 else "center",
        fontsize=9.5, color="#1E293B",
    )
    ax1.set_xlabel(x_label, fontsize=10.5, labelpad=8, color="#1E293B")
    ax1.set_ylabel(
        "Number of Reservations", fontsize=10, color="#475569", fontweight="bold", labelpad=8
    )
    ax1.tick_params(axis="y", labelsize=9, colors="#475569")
    ax1.set_ylim(0, ax1_top)
    ax1.yaxis.grid(True, linestyle="--", alpha=0.4, color="#CBD5E1")
    ax1.set_axisbelow(True)

    # Dual-axis Cancellation Rate (%)
    ax2 = ax1.twinx()
    line_color = "#E11D48"
    ax2.plot(
        x_pos, df_plot["cancellation_rate"],
        color=line_color, marker="o", linewidth=2.2, markersize=6.8,
        markerfacecolor=line_color, markeredgecolor="white", markeredgewidth=1.5,
        label="Cancellation Rate (%)", zorder=5,
    )

    for x, total, y in zip(x_pos, df_plot["total_reservations"], df_plot["cancellation_rate"]):
        offset, va = (
            ((0, -9), "top") if (y / ax2_top) < (total / ax1_top) else ((0, 9), "bottom")
        )
        ax2.annotate(
            rate_fmt.format(y), (x, y),
            textcoords="offset points", xytext=offset, ha="center", va=va,
            color=line_color, fontweight="bold", fontsize=8,
            bbox=dict(
                boxstyle="round,pad=0.2", facecolor="white",
                edgecolor=line_color, alpha=0.95, lw=0.9,
            ),
            zorder=6,
        )

    ax2.set_ylabel(
        "Cancellation Rate (%)", fontsize=10, color=line_color, fontweight="bold", labelpad=8
    )
    ax2.tick_params(axis="y", labelsize=9, colors=line_color)
    ax2.set_ylim(0, ax2_top)
    ax2.set_yticks([0, 20, 40, 60, 80, 100])
    ax2.grid(False)

    h1, l1 = ax1.get_legend_handles_labels()
    h2, l2 = ax2.get_legend_handles_labels()
    ax1.legend(
        h1 + h2, l1 + l2,
        loc="lower center", bbox_to_anchor=(0.5, 1.01),
        ncol=3, frameon=True, facecolor="white", edgecolor="#E2E8F0", fontsize=8.5,
    )

    ax1.spines["top"].set_visible(False)
    ax2.spines["top"].set_visible(False)
    ax2.spines["left"].set_visible(False)
    ax1.spines["left"].set_color("#CBD5E1")
    ax1.spines["bottom"].set_color("#CBD5E1")
    ax2.spines["right"].set_color("#FDA4AF")
    ax1.set_title(title_text, fontsize=11.5, fontweight="bold", color="#0F172A", pad=34)


def tampilkan_grafik(
    judul: str,
    label: list[str],
    nilai: list[float],
    warna: str = "#E63946",
    save_path: str | None = None,
):
    """Display and optionally save a clean data-quality diagnostic bar chart."""
    fig, ax = plt.subplots(figsize=(8, 4.5))
    bars = ax.bar(label, nilai, color=warna, width=0.55, alpha=0.9)

    for bar, val in zip(bars, nilai):
        ax.annotate(
            f"{val:,.0f}",
            (bar.get_x() + bar.get_width() / 2, val),
            textcoords="offset points", xytext=(0, 5),
            ha="center", va="bottom", fontsize=9.5, fontweight="bold", color="#1E293B",
        )

    ax.set_title(judul, fontsize=12, fontweight="bold", color="#0F172A", pad=12)
    ax.set_ylim(0, max(nilai) * 1.18 if nilai else 1)
    ax.yaxis.grid(True, linestyle="--", alpha=0.4, color="#CBD5E1")
    ax.set_axisbelow(True)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches="tight")
    plt.show()