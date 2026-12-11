/** @OnlyCurrentDoc */
/**
 * Cheers Monday Sheet - UPDATE 10 Dec 2026. Run once, then delete this script from the project.
 * Adds an "ALPR" row to the How It Works tab, right under the "Same as the ADA" row, explaining the ADA-like
 * player rating that the Bar Card now shows beside each player's 3DA and MPR. Changes no numbers and no formulas.
 * Safe to run again: it does nothing if the row is already there.
 *
 * HOW TO RUN: Extensions > Apps Script, + next to Files > Script, name it "update_alpr",
 * paste this file, Save, choose "update20261210", Run.
 */
function update20261210() {
  var ss = SpreadsheetApp.getActiveSpreadsheet(), hw = ss.getSheetByName('How It Works');
  if (!hw) throw new Error('How It Works tab not found');
  var last = hw.getLastRow(), same = 0, three = 0, hasRow = false;
  for (var r = 1; r <= last; r++) {
    var a = String(hw.getRange(r, 1).getValue());
    if (a === 'ALPR') hasRow = true;
    if (a === 'Same as the ADA') same = r;
    if (a === 'THE THREE HANDICAPS') three = r;
  }
  if (hasRow) { ss.toast('Row already there; nothing changed', 'Update 10 Dec', 8); return; }
  var at = same ? same + 1 : three;                          // just below "Same as the ADA", else above THE THREE HANDICAPS
  if (!at) throw new Error('Could not find where to put the row (no "Same as the ADA" or "THE THREE HANDICAPS" row)');

  var TEXT = 'ALPR is an ADA-like player rating. The Bar Card shows it beside each player\'s 3DA and MPR: 3DA ÷ 4 + 1.75 × MPR + 1.25, rounded to a whole number. ' +
    'It estimates the ADA\'s PPDA rating: within 1 of the ADA\'s number about 9 times in 10, and exactly right about half the time. ' +
    'The ADA works out PPDA from the weekly scoresheets, keeps a returning member\'s old average, and lets a committee adjust ratings, so no formula built on this season alone can match it exactly. ' +
    'ALPR is for information only: it never sets a handicap or a score. Full detail: DECISIONS.md, "ALPR" (github.com/kzeitz/cheers-bar-card).';

  hw.insertRowBefore(at);                                    // new row = `at`; the rows below move down one
  var cols = Math.max(2, hw.getLastColumn());
  hw.getRange(at - 1, 1, 1, cols).copyTo(hw.getRange(at, 1, 1, cols), SpreadsheetApp.CopyPasteType.PASTE_FORMAT, false);   // same look as the row above
  hw.getRange(at, 1).setValue('ALPR');
  hw.getRange(at, 2).setValue(TEXT);
  if (typeof protectAll === 'function') protectAll();
  ss.toast('Row added at ' + at + ' (expected 1 row, under "Same as the ADA")', 'Update 10 Dec done', 12);
}
