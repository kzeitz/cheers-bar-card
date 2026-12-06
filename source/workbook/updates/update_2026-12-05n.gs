/** @OnlyCurrentDoc */
/**
 * Cheers Monday Sheet - UPDATE 5 Dec 2026 (n). Run once, then delete this script from the project.
 * Adds a "Same as the ADA" row to the How It Works tab, just above THE THREE HANDICAPS, so players see first how
 * closely the rules follow the ADA's, and the reason for each difference. Changes no numbers and no formulas.
 * Safe to run again: it does nothing if the row is already there.
 *
 * HOW TO RUN: Extensions > Apps Script, + next to Files > Script, name it "update_n",
 * paste this file, Save, choose "update20261205n", Run.
 */
function update20261205n() {
  var ss = SpreadsheetApp.getActiveSpreadsheet(), hw = ss.getSheetByName('How It Works');
  if (!hw) throw new Error('How It Works tab not found');
  var last = hw.getLastRow(), at = 0, hasRow = false;
  for (var r = 1; r <= last; r++) {
    var a = String(hw.getRange(r, 1).getValue());
    if (a === 'Same as the ADA') hasRow = true;
    if (a === 'THE THREE HANDICAPS') at = r;
  }
  if (hasRow) { ss.toast('Row already there; nothing changed', 'Update 5 Dec (n)', 8); return; }
  if (!at) throw new Error('Could not find the THE THREE HANDICAPS row');

  var TEXT = 'The handicap is the ADA Neutralizer\'s method: the lower side starts at 501 × (lower ÷ higher), and cricket free marks are 21 × (1 − lower ÷ higher), ' +
    'placed the ADA\'s way (any numbers, no more than 2 on one number). Player of the Week uses the ADA Member of the Week recipe: beat your own rating, win games, ' +
    'earn bonuses for big shots. Where we differ, there is a reason. Cricket head starts come from cricket averages (MPR), because the Neutralizer uses one 01-based rating for both games ' +
    'and a pair better at cricket than at 01 gets more help than it needs. Head starts are capped (175 points, 7 marks) so no team starts more than about a third of the game ahead. ' +
    'Every turn counts toward beating your own rating, so no single turn decides a week. Skill and finishing are added so a high average is a small advantage, not a penalty. ' +
    'Full detail: DECISIONS.md, "How this compares with the ADA\'s rules" (github.com/kzeitz/cheers-bar-card).';

  hw.insertRowBefore(at);                                   // new row = `at`; THE THREE HANDICAPS moves down one
  var src = hw.getRange(at - 1, 1, 1, Math.max(2, hw.getLastColumn()));   // the row above (Hover / tap for answers) has the label + text look
  src.copyTo(hw.getRange(at, 1, 1, Math.max(2, hw.getLastColumn())), SpreadsheetApp.CopyPasteType.PASTE_FORMAT, false);
  hw.getRange(at, 1).setValue('Same as the ADA');
  hw.getRange(at, 2).setValue(TEXT);
  if (typeof protectAll === 'function') protectAll();
  ss.toast('Row added at ' + at + ' (expected 1 row, above THE THREE HANDICAPS)', 'Update 5 Dec (n) done', 12);
}
