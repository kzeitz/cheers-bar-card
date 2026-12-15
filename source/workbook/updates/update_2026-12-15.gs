/** @OnlyCurrentDoc */
/**
 * Cheers Monday Sheet - UPDATE 15 Dec 2026. Run once, then delete this script from the project.
 * Does two things on the How It Works tab, and changes no numbers and no formulas:
 *   1. Rewrites the "ALPR" row: the Bar Card's ALPR constant went from 1.25 to 1 (Bar Card v0.12.5),
 *      and the accuracy figures were re-checked on the full Wednesday season.
 *   2. Adds an "About the names" row just below it: this is an independent league project, not affiliated
 *      with or endorsed by the ADA, NDA, DartConnect or DARTSLIVE (the same notice as in DECISIONS.md).
 * Safe to run again: it rewrites the same two rows and never adds the second one twice.
 *
 * HOW TO RUN: Extensions > Apps Script, + next to Files > Script, name it "update_alpr_text",
 * paste this file, Save, choose "update20261215", Run.
 */
function update20261215() {
  var ss = SpreadsheetApp.getActiveSpreadsheet(), hw = ss.getSheetByName('How It Works');
  if (!hw) throw new Error('How It Works tab not found');
  var last = hw.getLastRow(), alprRow = 0, namesRow = 0;
  for (var r = 1; r <= last; r++) {
    var a = String(hw.getRange(r, 1).getValue());
    if (a === 'ALPR') alprRow = r;
    if (a === 'About the names') namesRow = r;
  }
  if (!alprRow) throw new Error('No "ALPR" row found on How It Works (run update_2026-12-10.gs first)');

  var ALPR = 'ALPR is an ADA-like player rating. The Bar Card shows it beside each player\'s 3DA and MPR: 3DA ÷ 4 + 1.75 × MPR + 1, rounded to a whole number. ' +
    'It estimates the ADA\'s PPDA rating: within 1 of the ADA\'s number 92% of the time, and exactly right 47% of the time (checked on the full Wednesday season). ' +
    'The ADA works out PPDA from the weekly scoresheets, keeps a returning member\'s old average, and lets a committee adjust ratings, so no formula built on this season alone can match it exactly. ' +
    'ALPR is for information only: it never sets a handicap or a score. Full detail: DECISIONS.md, "ALPR" (github.com/kzeitz/cheers-bar-card).';
  var NAMES = 'This is an independent league project. It is not affiliated with or endorsed by the American Darters Association (ADA), the National Dart Association (NDA), DartConnect or DARTSLIVE. ' +
    'Neutralizer®, PPDA, Member of the Week and the other names used here belong to their owners and appear only to say what we compared with. ' +
    'The results, ratings and standings come from DartConnect\'s public pages and from league reports, and the rules are described in our own words. ' +
    'Full notice: DECISIONS.md (github.com/kzeitz/cheers-bar-card).';

  hw.getRange(alprRow, 2).setValue(ALPR);
  var added = false;
  if (!namesRow) {
    hw.insertRowAfter(alprRow);                                   // new row = alprRow + 1; the rows below move down one
    namesRow = alprRow + 1;
    var cols = Math.max(2, hw.getLastColumn());
    hw.getRange(alprRow, 1, 1, cols).copyTo(hw.getRange(namesRow, 1, 1, cols), SpreadsheetApp.CopyPasteType.PASTE_FORMAT, false);   // same look as the ALPR row
    hw.getRange(namesRow, 1).setValue('About the names');
    added = true;
  }
  hw.getRange(namesRow, 2).setValue(NAMES);
  if (added && typeof protectAll === 'function') protectAll();
  ss.toast('ALPR row updated (row ' + alprRow + '); "About the names" ' + (added ? 'row added at ' : 'row updated at ') + namesRow, 'Update 15 Dec done', 12);
}
