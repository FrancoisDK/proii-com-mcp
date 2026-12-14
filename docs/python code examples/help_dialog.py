from PySide6.QtWidgets import QDialog, QDialogButtonBox, QTabWidget, QTextBrowser, QVBoxLayout


OVERVIEW_HTML = """
<html><body style="font-family: Segoe UI, Arial, sans-serif; line-height: 1.35;">
<h2>PRO/II Data Exporter</h2>
<p><b>Version:</b> 0.1.0<br><b>Author:</b> Francois de Klerk</p>
<p>This tool exports PRO/II simulation data into Excel workbooks with two operating modes:</p>
<ul>
    <li><b>Data Only (.xlsx)</b>: writes process data sheets only.</li>
    <li><b>Full Monty (.xlsm)</b>: writes process data, injects custom ribbon UI, and imports built-in VBA modules.</li>
</ul>
<p><b>Exported sections</b> include Streams, Calculators, Pumps, Heat Exchangers, Compressors, Columns, Flash units, and Components.</p>
<p><b>Status area</b> (below Batch Processing) shows high-level progress with percentages and stage names. Hover to view full detail.</p>
</body></html>
"""

WORKFLOW_HTML = """
<html><body style="font-family: Segoe UI, Arial, sans-serif; line-height: 1.35;">
<h2>Workflow / How-To</h2>
<h3>Single Export</h3>
<ol>
    <li>Click <b>Open Pro/II File</b> and select a <code>.pr1</code> or <code>.prz</code> file.</li>
    <li>Choose export mode:
        <ul>
            <li><b>Data Only</b> for <code>.xlsx</code></li>
            <li><b>Full Monty</b> for <code>.xlsm</code> with ribbon + VBA</li>
        </ul>
    </li>
    <li>Provide a sheet prefix (for example <code>SOR</code>).</li>
    <li>Monitor progress in the status bar and detailed logs in the terminal panel.</li>
</ol>

<h3>Batch Export</h3>
<ol>
    <li>Use <b>Add Entry</b> to define Case Name, Workbook Path, and Simulation Path.</li>
    <li>Optionally save/load batch definitions as JSON.</li>
    <li>Run one of:
        <ul>
            <li><b>Export Batch (Auto)</b>: respects each row extension.</li>
            <li><b>Batch Data Only</b>: forces <code>.xlsx</code>.</li>
            <li><b>Batch Full Monty</b>: forces <code>.xlsm</code> with ribbon + VBA.</li>
        </ul>
    </li>
</ol>

<h3>Best Practice</h3>
<p>For consistent reporting templates, keep a standard prefix convention and use <b>Full Monty</b> for engineering sheets that depend on ribbon/VBA formulas.</p>
</body></html>
"""

RIBBON_HTML = """
<html><body style="font-family: Segoe UI, Arial, sans-serif; line-height: 1.35;">
<h2>Ribbon and VBA</h2>
<p><b>Full Monty</b> performs three steps after data export:</p>
<ol>
    <li>Inject custom ribbon XML and image assets.</li>
    <li>Import built-in VBA modules from the app assets.</li>
    <li>Save workbook as macro-enabled output.</li>
</ol>

<h3>Manual VBA Actions</h3>
<ul>
    <li><b>Import VBA Modules...</b>: import modules from a user-selected folder of <code>.bas</code> files.</li>
    <li><b>Re-import App VBA into Workbook...</b>: uses the same built-in module list as Full Monty for consistency.</li>
</ul>

<h3>Excel Trust Center Requirement</h3>
<p>Enable <b>Trust access to the VBA project object model</b> in Excel Trust Center to allow module import.</p>
</body></html>
"""

TROUBLESHOOTING_HTML = """
<html><body style="font-family: Segoe UI, Arial, sans-serif; line-height: 1.35;">
<h2>Troubleshooting</h2>
<h3>Common Issues</h3>
<ul>
    <li><b>Workbook locked</b>: close Excel instances using the file, then retry.</li>
    <li><b>VBA import blocked</b>: enable VBA project trust setting in Excel.</li>
    <li><b>No module named ...</b>: run app with project venv Python and install dependencies from <code>pyproject.toml</code>.</li>
    <li><b>Ribbon not visible</b>: ensure output is <code>.xlsm</code> and Full Monty mode was used.</li>
</ul>

<h3>Log Interpretation</h3>
<p>The terminal panel contains detailed operation logs. The status bar is an overview indicator and may summarize multiple log steps.</p>

<h3>Support</h3>
<p>For support/bug reports: <a href="mailto:Francois.deKlerk@Shell.com">Francois.deKlerk@Shell.com</a></p>
</body></html>
"""

RELEASE_NOTES_HTML = """
<html><body style="font-family: Segoe UI, Arial, sans-serif; line-height: 1.35;">
<h2>Release Notes</h2>
<h3>2026-06-25</h3>
<ul>
    <li>Updates pending - document recent changes here.</li>
</ul>

<h3>2026-04-04</h3>
<ul>
    <li>Added app-wide overview status bar below Batch Processing section.</li>
    <li>Added progress percentage updates for single and batch export workflows.</li>
    <li>Progress now includes PRO/II import stage counts (Streams, Pumps, Compressors, etc.).</li>
    <li>Added compact status text with detailed hover tooltip.</li>
    <li>Reweighted progress so PRO/II import stages consume more of the bar.</li>
    <li>Added <b>Re-import App VBA</b> actions (menu + toolbar) aligned to Full Monty module pipeline.</li>
    <li>Upgraded Help into tabbed documentation (Overview, Workflow, Ribbon+VBA, Troubleshooting).</li>
</ul>

<h3>2026-04-03</h3>
<ul>
    <li>Expanded ribbon stream property workflow to linked-cell formula pattern for natural Excel recalculation.</li>
    <li>Added case-based stream selector and component criteria concept tools in ribbon.</li>
    <li>Added component-driven lookup formula insertion helpers.</li>
    <li>Improved ribbon layout grouping for stream and component workflows.</li>
    <li>Hardened Excel COM setup to avoid failures when <code>Excel.Application.Visible</code> cannot be set.</li>
    <li>Improved cleanup and repository hygiene for local/generated artifacts.</li>
</ul>

<p><b>Tip:</b> Use this tab as a quick reference after updates to confirm new capabilities in your installed build.</p>
</body></html>
"""


def _tab_html(content: str) -> QTextBrowser:
    view = QTextBrowser()
    view.setOpenExternalLinks(True)
    view.setHtml(content)
    return view


def show_about_dialog(parent) -> None:
    dlg = QDialog(parent)
    dlg.setWindowTitle("PRO/II Data Exporter - Help")
    dlg.resize(900, 640)

    root_layout = QVBoxLayout(dlg)
    tabs = QTabWidget()
    tabs.addTab(_tab_html(OVERVIEW_HTML), "Overview")
    tabs.addTab(_tab_html(WORKFLOW_HTML), "Workflow / How-To")
    tabs.addTab(_tab_html(RIBBON_HTML), "Ribbon + VBA")
    tabs.addTab(_tab_html(TROUBLESHOOTING_HTML), "Troubleshooting")
    tabs.addTab(_tab_html(RELEASE_NOTES_HTML), "Release Notes")
    root_layout.addWidget(tabs)

    buttons = QDialogButtonBox(QDialogButtonBox.Ok)
    buttons.accepted.connect(dlg.accept)
    root_layout.addWidget(buttons)
    dlg.exec()
