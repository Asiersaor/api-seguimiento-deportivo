# Hoja de estilos CSS del dashboard.

CSS = """
<style>
:root {
    --panel: #111A2E;
    --panel-2: #0F172A;
    --border: #1E293B;
    --muted: #94A3B8;
    --cyan: #22D3EE;
    --green: #22C55E;
}

.block-container {
    padding-top: 4.5rem;
    padding-bottom: 2.5rem;
    max-width: 1400px;
}

/* Barra superior */
.topbar {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 16px;
    background: linear-gradient(135deg, #111A2E 0%, #0D1628 100%);
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 16px 22px;
    margin-bottom: 22px;
}
.brand {
    display: flex;
    align-items: center;
    gap: 14px;
}
.brand-mark {
    width: 46px;
    height: 46px;
    border-radius: 12px;
    display: grid;
    place-items: center;
    font-size: 1.5rem;
    background: rgba(34, 211, 238, 0.1);
    border: 1px solid rgba(34, 211, 238, 0.35);
    box-shadow: 0 0 22px rgba(34, 211, 238, 0.18);
}
.brand-title {
    font-size: 1.02rem;
    font-weight: 800;
    letter-spacing: 0.12em;
    color: #F8FAFC;
}
.brand-sub {
    font-size: 0.78rem;
    color: var(--muted);
    margin-top: 2px;
}
.topbar-tag {
    font-size: 0.72rem;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: var(--cyan);
    border: 1px solid rgba(34, 211, 238, 0.35);
    background: rgba(34, 211, 238, 0.08);
    padding: 6px 12px;
    border-radius: 999px;
    white-space: nowrap;
}

/* Ficha del jugador */
.player-hero {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 14px;
    margin-bottom: 16px;
}
.player-name {
    font-size: 1.9rem;
    font-weight: 800;
    letter-spacing: -0.02em;
    color: #F8FAFC;
    line-height: 1.1;
}
.chips {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
}
.chip {
    font-size: 0.8rem;
    color: #CBD5E1;
    background: var(--panel);
    border: 1px solid var(--border);
    padding: 6px 12px;
    border-radius: 999px;
}
.chip strong { color: #F8FAFC; }

/* Tarjetas KPI */
.kpi-grid {
    display: grid;
    grid-template-columns: repeat(5, minmax(0, 1fr));
    gap: 14px;
    margin: 4px 0 20px;
}
.kpi-card {
    background: linear-gradient(180deg, #121C33 0%, #0F172A 100%);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 15px 17px;
    box-shadow: 0 12px 30px rgba(0, 0, 0, 0.25);
    position: relative;
    overflow: hidden;
}
.kpi-card::after {
    content: "";
    position: absolute;
    inset: 0 0 auto 0;
    height: 2px;
    background: var(--accent);
    opacity: 0.9;
}
.kpi-card.cyan { --accent: var(--cyan); --accent-soft: rgba(34, 211, 238, 0.12); --accent-border: rgba(34, 211, 238, 0.3); }
.kpi-card.green { --accent: var(--green); --accent-soft: rgba(34, 197, 94, 0.12); --accent-border: rgba(34, 197, 94, 0.3); }
.kpi-head {
    display: flex;
    align-items: center;
    gap: 10px;
}
.kpi-icon {
    width: 34px;
    height: 34px;
    border-radius: 9px;
    display: grid;
    place-items: center;
    color: var(--accent);
    background: var(--accent-soft);
    border: 1px solid var(--accent-border);
    flex-shrink: 0;
}
.kpi-icon svg { width: 18px; height: 18px; }
.kpi-label {
    font-size: 0.7rem;
    letter-spacing: 0.07em;
    text-transform: uppercase;
    color: var(--muted);
    font-weight: 600;
}
.kpi-value {
    font-size: 1.95rem;
    font-weight: 700;
    color: #F8FAFC;
    line-height: 1.1;
    margin-top: 12px;
}
.kpi-unit {
    font-size: 0.78rem;
    color: var(--muted);
    font-weight: 500;
    margin-left: 4px;
}
@media (max-width: 1050px) { .kpi-grid { grid-template-columns: repeat(3, minmax(0, 1fr)); } }
@media (max-width: 680px) { .kpi-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); } }

/* Paneles */
[data-testid="stVerticalBlockBorderWrapper"] {
    background: linear-gradient(180deg, #121C33 0%, #0E1729 100%);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 6px 4px;
    box-shadow: 0 12px 30px rgba(0, 0, 0, 0.22);
}
.panel-title {
    font-size: 0.92rem;
    font-weight: 700;
    letter-spacing: 0.07em;
    text-transform: uppercase;
    color: #F8FAFC;
    margin-bottom: 2px;
}
.panel-sub {
    font-size: 0.78rem;
    color: var(--muted);
    margin-bottom: 8px;
}

/* Barras por eje */
.axis-item { margin-bottom: 14px; }
.axis-item:last-child { margin-bottom: 0; }
.axis-head {
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    font-size: 0.86rem;
    color: #E2E8F0;
    margin-bottom: 6px;
}
.axis-val { font-weight: 700; color: var(--cyan); }
.axis-val.green { color: var(--green); }
.axis-track {
    height: 9px;
    background: #0B1220;
    border: 1px solid var(--border);
    border-radius: 999px;
    overflow: hidden;
}
.axis-fill {
    height: 100%;
    border-radius: 999px;
    background: linear-gradient(90deg, #0891B2, #22D3EE);
}
.axis-fill.green { background: linear-gradient(90deg, #16A34A, #4ADE80); }

/* Totales */
.totales-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
    gap: 10px;
    margin-top: 6px;
}
.total-item {
    background: #0B1220;
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 10px 13px;
}
.total-label {
    font-size: 0.68rem;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    color: var(--muted);
}
.total-value {
    font-size: 1.25rem;
    font-weight: 700;
    color: #F8FAFC;
    margin-top: 2px;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: #0D1628;
    border-right: 1px solid var(--border);
}
.sidebar-brand {
    font-size: 0.9rem;
    font-weight: 800;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    color: #F8FAFC;
    margin-bottom: 2px;
}
.sidebar-sub {
    font-size: 0.78rem;
    color: var(--muted);
    margin-bottom: 16px;
}

/* Selectboxes con el mismo lenguaje visual que los paneles */
div[data-baseweb="select"] > div {
    background-color: #0B1220;
    border: 1px solid var(--border);
    border-radius: 10px;
    min-height: 44px;
    color: #E2E8F0;
    box-shadow: none;
    transition: border-color 0.15s ease, box-shadow 0.15s ease;
}
div[data-baseweb="select"] > div:hover {
    border-color: rgba(34, 211, 238, 0.45);
}
div[data-baseweb="select"] > div:focus-within {
    border-color: var(--cyan);
    box-shadow: 0 0 0 2px rgba(34, 211, 238, 0.18);
}
div[data-baseweb="select"] > div > div {
    color: #E2E8F0;
}
div[data-baseweb="select"] svg {
    color: var(--cyan);
}
div[data-baseweb="popover"] ul[data-baseweb="menu"],
div[data-baseweb="popover"] ul[role="listbox"] {
    background-color: #0F172A;
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 4px;
    box-shadow: 0 18px 40px rgba(0, 0, 0, 0.45);
}
div[data-baseweb="popover"] li[role="option"] {
    background-color: transparent;
    color: #E2E8F0;
    border-radius: 8px;
    font-size: 0.9rem;
}
div[data-baseweb="popover"] li[role="option"]:hover {
    background-color: rgba(34, 211, 238, 0.12);
    color: #F8FAFC;
}
div[data-baseweb="popover"] li[role="option"][aria-selected="true"] {
    background-color: rgba(34, 211, 238, 0.16);
    color: var(--cyan);
}

/* Titulo de cada grupo del formulario de estadisticas */
.form-group-title {
    font-size: 0.68rem;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: var(--cyan);
    font-weight: 700;
    margin: 12px 0 0;
}
</style>
"""
