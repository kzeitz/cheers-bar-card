/** @OnlyCurrentDoc */
/**
 * Cheers Monday Sheet - UPDATE 8 Dec 2026. Run once, then delete this script from the project.
 * Adds the waiting-matches import to the Stats Feed tab (cell X1, columns X:AC: Week, Date, Home, Away, Status, Deadline).
 * It lists every scheduled match with no DartConnect result: Waiting, or Overdue after 10 days. A match drops off the
 * list by itself once DartConnect has its result. Changes nothing else. Safe to run again.
 * (sheet_automation.gs now creates the same import, so a future setupAutomation() run keeps it.)
 * It also adds columns to the tab if it has fewer than 29 (AC), because an import can't expand a sheet by itself.
 *
 * The CSV is written by the weekly update, so X1 shows an error or "Loading" until a weekly update that includes
 * reports/waiting_matches.csv has been merged on GitHub. That is expected; it fills in by itself afterwards.
 *
 * HOW TO RUN: Extensions > Apps Script, + next to Files > Script, name it "update_waiting",
 * paste this file, Save, choose "update20261208", Run.
 */
function update20261208() {
  var ss = SpreadsheetApp.getActiveSpreadsheet(), feed = ss.getSheetByName('Stats Feed');
  if (!feed) throw new Error('Stats Feed tab not found');
  if (feed.getMaxColumns() < 29) feed.insertColumnsAfter(feed.getMaxColumns(), 29 - feed.getMaxColumns());
  var url = 'https://raw.githubusercontent.com/kzeitz/cheers-bar-card/main/reports/waiting_matches.csv';
  var cell = feed.getRange('X1'), f = cell.getFormula();
  if (f && f.indexOf('waiting_matches.csv') >= 0) { ss.toast('Waiting matches import already there; nothing changed', 'Update 8 Dec', 8); return; }
  if (f || cell.getValue() !== '') throw new Error('Stats Feed X1 already holds something else; nothing changed');
  cell.setFormula('=IMPORTDATA("' + url + '")');
  cell.setNote('Read automatically from reports/waiting_matches.csv on GitHub, written by the weekly update. Don\'t type here.');
  SpreadsheetApp.flush();
  if (typeof protectAll === 'function') protectAll();
  ss.toast('Waiting matches import added at Stats Feed X1 (it shows an error until the weekly update that creates the file is merged)', 'Update 8 Dec done', 15);
}
