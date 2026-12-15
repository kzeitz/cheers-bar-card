/** @OnlyCurrentDoc */
/**
 * Cheers Monday Sheet - UPDATE 15 Dec 2026. Run once, then delete this script from the project.
 * Changes the wording of the "ALPR" row on the How It Works tab: the Bar Card's ALPR constant went from 1.25 to 1
 * (Bar Card v0.12.5), and the accuracy figures were re-checked on the full Wednesday season.
 * Changes no numbers and no formulas. Safe to run again: it just rewrites the same text.
 *
 * HOW TO RUN: Extensions > Apps Script, + next to Files > Script, name it "update_alpr_text",
 * paste this file, Save, choose "update20261215", Run.
 */
function update20261215() {
  var ss = SpreadsheetApp.getActiveSpreadsheet(), hw = ss.getSheetByName('How It Works');
  if (!hw) throw new Error('How It Works tab not found');
  var last = hw.getLastRow(), row = 0;
  for (var r = 1; r <= last; r++) {
    if (String(hw.getRange(r, 1).getValue()) === 'ALPR') { row = r; break; }
  }
  if (!row) throw new Error('No "ALPR" row found on How It Works (run update_2026-12-10.gs first)');

  var TEXT = 'ALPR is an ADA-like player rating. The Bar Card shows it beside each player\'s 3DA and MPR: 3DA ÷ 4 + 1.75 × MPR + 1, rounded to a whole number. ' +
    'It estimates the ADA\'s PPDA rating: within 1 of the ADA\'s number 92% of the time, and exactly right 47% of the time (checked on the full Wednesday season). ' +
    'The ADA works out PPDA from the weekly scoresheets, keeps a returning member\'s old average, and lets a committee adjust ratings, so no formula built on this season alone can match it exactly. ' +
    'ALPR is for information only: it never sets a handicap or a score. Full detail: DECISIONS.md, "ALPR" (github.com/kzeitz/cheers-bar-card).';
  hw.getRange(row, 2).setValue(TEXT);
  ss.toast('ALPR row updated (row ' + row + ')', 'Update 15 Dec done', 10);
}
