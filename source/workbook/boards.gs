/** @OnlyCurrentDoc */
/**
 * Cheers Monday Sheet - BOARDS (7 Dec 2026). KEEP this script in the Sheet's Apps Script project.
 *
 * What it does: when DartConnect gives no board assignments, the Sheet can draw them for the night and the Bar Card
 * shows each matchup's board. You can type over any drawn board.
 *
 *   Boards tab (yellow cells are yours):
 *     B1  Venue in use (pick from the list in A7:A12)
 *     B2  Random draw on? (Yes / No). "Draw boards" sets it to Yes. Set it to No to ignore drawn boards.
 *     B3  Night to draw (yyyy-mm-dd). Fills itself with the next league night; type another date for a makeup.
 *     A7:B12  Venues: a name and its boards, comma separated. Add a venue by filling the next row.
 *     Row 16 on: one row per match. D = the random draw (written by the script), E = Override (type a board here).
 *     F = what the card will show: Override if typed, otherwise the draw (when B2 is Yes), otherwise nothing.
 *   Boards Feed tab: the small table the Bar Card reads (Date, Home, Away, Override, Random).
 *
 * Order the card uses: a board typed in E (override), then a board DartConnect gives, then the random draw. If none of
 * them has one, the card keeps showing "No board assignments yet."
 *
 * Menu: "Boards" > Draw boards (shuffles the venue's boards across the night's matches, no repeats; re-drawing keeps
 * your overrides) and Turn random boards off.
 *
 * HOW TO SET UP (once): Extensions > Apps Script, + next to Files > Script, name it "boards", paste this file, Save,
 * choose "setupBoards", Run (approve the permission prompt). Then publish the feed so the card can read it:
 *   File > Share > Publish to web > pick the "Boards Feed" tab and "Comma-separated values (.csv)" > Publish.
 * Copy the link and send it to Claude; it goes into the card (BOARDS_URL in source/card/card.js). The link shows only
 * team names and board names.
 */
var BOARDS_SHEET = 'Boards', BOARDS_FEED = 'Boards Feed', B_FIRST = 17, B_LAST = 300, B_YELLOW = '#ffff00';
var SCHEDULE_URL = 'https://raw.githubusercontent.com/kzeitz/cheers-bar-card/main/source/data/dartconnect_exports/schedule.csv';

function setupBoards() {
  var ss = SpreadsheetApp.getActiveSpreadsheet();

  // Stats Feed: the DartConnect schedule (Round, Date, Home, Away) in S:V
  var feed = ss.getSheetByName('Stats Feed') || ss.insertSheet('Stats Feed');
  feed.getRange('S1').setFormula('=IMPORTDATA("' + SCHEDULE_URL + '")');
  feed.getRange('S1').setNote('Read automatically from source/data/dartconnect_exports/schedule.csv on GitHub. Don\'t type here.');

  // Boards tab
  var sh = ss.getSheetByName(BOARDS_SHEET) || ss.insertSheet(BOARDS_SHEET);
  sh.setTabColor('#4a86e8');
  sh.getRange('A1:A3').setValues([['Venue in use'], ['Random draw on?'], ['Night to draw']]).setFontWeight('bold');
  sh.getRange('A5').setValue('Venues').setFontWeight('bold');
  sh.getRange('A6:B6').setValues([['Venue', 'Boards (comma separated, exactly as labeled at the venue)']]).setFontWeight('bold');
  if (!sh.getRange('A7').getValue()) sh.getRange('A7:B7').setValues([['Cheers', 'Board-1, Board-2, Board-3, Board-4, Board-6']]);
  if (!sh.getRange('B1').getValue()) sh.getRange('B1').setValue('Cheers');
  if (!sh.getRange('B2').getValue()) sh.getRange('B2').setValue('No');
  sh.getRange('B1').setDataValidation(SpreadsheetApp.newDataValidation().requireValueInRange(sh.getRange('A7:A12'), true).setAllowInvalid(false).build());
  sh.getRange('B2').setDataValidation(SpreadsheetApp.newDataValidation().requireValueInList(['Yes', 'No'], true).setAllowInvalid(false).build());
  if (!sh.getRange('B3').getFormula() && !sh.getRange('B3').getValue()) {
    var N = "'Stats Feed'!$N$2:$N";
    sh.getRange('B3').setFormula('=IFERROR(TEXT(MINIFS(' + N + ',' + N + ',">="&TODAY()),"yyyy-mm-dd"),"")');
  }
  sh.getRange('B3').setNumberFormat('@');
  sh.getRange('A14').setValue('Matches and boards (the script fills A:D when you draw; type overrides in E)').setFontWeight('bold');
  sh.getRange('A16:F16').setValues([['Date', 'Home', 'Away', 'Random draw', 'Override (type a board)', 'Shown on the card']]).setFontWeight('bold');
  sh.getRange(B_FIRST, 1, B_LAST - B_FIRST + 1, 1).setNumberFormat('@');
  var f = [];
  for (var r = B_FIRST; r <= B_LAST; r++) f.push(['=IF(A' + r + '="","",IF(E' + r + '<>"",E' + r + ',IF($B$2="Yes",D' + r + ',"")))']);
  sh.getRange(B_FIRST, 6, f.length, 1).setFormulas(f);
  ['B1:B3', 'A7:B12'].forEach(function (a) { sh.getRange(a).setBackground(B_YELLOW); });
  sh.getRange(B_FIRST, 5, B_LAST - B_FIRST + 1, 1).setBackground(B_YELLOW);
  sh.setColumnWidth(1, 120); sh.setColumnWidth(2, 220); sh.setColumnWidth(3, 220); sh.setColumnWidth(4, 110); sh.setColumnWidth(5, 170); sh.setColumnWidth(6, 150);

  // Boards Feed tab: what the card reads
  var bf = ss.getSheetByName(BOARDS_FEED) || ss.insertSheet(BOARDS_FEED);
  bf.setTabColor('#999999');
  bf.getRange('A1:E1').setValues([['Date', 'Home', 'Away', 'Override', 'Random']]).setFontWeight('bold');
  bf.getRange('A2').setFormula('=IFERROR(QUERY({' + BOARDS_SHEET + '!A' + B_FIRST + ':C' + B_LAST + ',' + BOARDS_SHEET + '!E' + B_FIRST + ':E' + B_LAST +
    ',ARRAYFORMULA(IF(' + BOARDS_SHEET + '!$B$2="Yes",' + BOARDS_SHEET + '!D' + B_FIRST + ':D' + B_LAST + ',""))},"select * where Col1 is not null and Col1 <> \'\'",0),"")');
  bf.getRange('A:A').setNumberFormat('@');
  bf.getRange('G1').setValue('Publish this tab to the web as CSV (File > Share > Publish to web). The Bar Card reads it. Don\'t type here.');

  // menu, via an installable open trigger (the project already has an onOpen for the Cheers menu)
  var has = ScriptApp.getProjectTriggers().some(function (g) { return g.getHandlerFunction() === 'addBoardsMenu_'; });
  if (!has) ScriptApp.newTrigger('addBoardsMenu_').forSpreadsheet(ss).onOpen().create();
  try { addBoardsMenu_(); } catch (e) { Logger.log('Menu will appear when the Sheet is reloaded (' + e.message + ')'); }   // no menu from the editor; the open trigger adds it

  if (typeof protectAll === 'function') protectAll();
  Logger.log('Boards set up. Venues in A7:B12, trigger ' + (has ? 'already there' : 'created') + '. Next: publish the Boards Feed tab as CSV.');
  ss.toast('Boards tab ready. Use the Boards menu > Draw boards. Then publish the Boards Feed tab as CSV.', 'Boards set up', 20);
}

function addBoardsMenu_() {
  SpreadsheetApp.getUi().createMenu('Boards')
    .addItem('Draw boards', 'drawBoards')
    .addItem('Turn random boards off', 'randomBoardsOff')
    .addToUi();
}

function venueBoards_(sh) {
  var name = String(sh.getRange('B1').getValue()).trim();
  var rows = sh.getRange('A7:B12').getValues();
  for (var i = 0; i < rows.length; i++) {
    if (String(rows[i][0]).trim() === name) {
      return String(rows[i][1]).split(',').map(function (x) { return x.trim(); }).filter(function (x) { return x; });
    }
  }
  return [];
}

/** Matches for one night (yyyy-mm-dd) from the DartConnect schedule on Stats Feed S:V, byes left out. */
function isoOf_(v) {
  if (Object.prototype.toString.call(v) === '[object Date]') return Utilities.formatDate(v, Session.getScriptTimeZone(), 'yyyy-MM-dd');
  if (typeof v === 'number' && v > 30000 && v < 80000) return new Date(Date.UTC(1899, 11, 30) + Math.round(v) * 86400000).toISOString().slice(0, 10);   // a date typed as a serial number
  var d = String(v).trim(), m = d.match(/^(\d{1,2})\/(\d{1,2})\/(\d{4})/);
  return m ? m[3] + '-' + ('0' + m[1]).slice(-2) + '-' + ('0' + m[2]).slice(-2) : d.slice(0, 10);
}
var SCHEDULE_NOTE_ = '';
function matchesFor_(ss, iso) {
  var feed = ss.getSheetByName('Stats Feed'), out = [];
  SCHEDULE_NOTE_ = '';
  if (!feed) { SCHEDULE_NOTE_ = 'There is no Stats Feed tab.'; return out; }
  if (feed.getLastRow() < 2) { SCHEDULE_NOTE_ = 'Stats Feed S1 shows "' + feed.getRange('S1').getDisplayValue() + '" and no rows loaded.'; return out; }
  var rng = feed.getRange(2, 19, feed.getLastRow() - 1, 4);                       // S:V = Round, Date, Home, Away
  var vals = rng.getValues(), shown = rng.getDisplayValues();
  vals.forEach(function (r, i) {
    var day = isoOf_(r[1]);
    if (day !== iso) return;
    var home = String(shown[i][2]).trim(), away = String(shown[i][3]).trim();
    if (!home || !away || home === '- BYE -' || away === '- BYE -') return;
    out.push([home, away]);
  });
  if (!out.length) SCHEDULE_NOTE_ = 'Stats Feed S:V has ' + vals.length + ' row(s); the first reads "' + shown[0].join(' | ') + '". S1 shows "' + feed.getRange('S1').getDisplayValue() + '".';
  return out;
}

function shuffle_(a) {
  for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)), t = a[i]; a[i] = a[j]; a[j] = t; }
  return a;
}

/** Shuffles the venue's boards across the night's matches (no repeats) and writes them to the Boards tab. Keeps overrides. */
function drawBoards() {
  var ss = SpreadsheetApp.getActiveSpreadsheet(), sh = ss.getSheetByName(BOARDS_SHEET);
  if (!sh) throw new Error('Run setupBoards first');
  var night = String(sh.getRange('B3').getDisplayValue()).trim();
  if (!/^\d{4}-\d{2}-\d{2}$/.test(night)) throw new Error('Type the night as yyyy-mm-dd in cell B3');
  var boards = venueBoards_(sh);
  if (!boards.length) throw new Error('No boards listed for the venue in B1. Check A7:B12');
  var ms = matchesFor_(ss, night);
  if (!ms.length) throw new Error('No matches on the schedule for ' + night + '. ' + SCHEDULE_NOTE_);

  var data = sh.getRange(B_FIRST, 1, B_LAST - B_FIRST + 1, 5).getDisplayValues(), keep = [], over = {};
  data.forEach(function (r) {
    if (!r[0]) return;
    if (r[0] === night) { if (r[4]) over[r[1] + '|' + r[2]] = r[4]; }
    else keep.push(r);
  });
  var order = shuffle_(boards.slice());
  ms.forEach(function (m, i) { keep.push([night, m[0], m[1], order[i] || '', over[m[0] + '|' + m[1]] || '']); });
  if (keep.length > B_LAST - B_FIRST + 1) throw new Error('The Boards table is full (row ' + B_LAST + '). Delete old rows first.');

  sh.getRange(B_FIRST, 1, B_LAST - B_FIRST + 1, 1).setNumberFormat('@');
  sh.getRange(B_FIRST, 1, B_LAST - B_FIRST + 1, 5).clearContent();
  sh.getRange(B_FIRST, 1, keep.length, 5).setValues(keep);
  sh.getRange('B2').setValue('Yes');
  var short = ms.length - boards.length;
  Logger.log('Drew boards for ' + night + ': ' + ms.length + ' matches, ' + boards.length + ' boards');
  ss.toast(ms.length + ' matches drawn for ' + night + (short > 0 ? '. ' + short + ' match(es) have no board: only ' + boards.length + ' boards listed.' : '.') +
    ' Type in Override (column E) to change one.', 'Boards drawn', 15);
}

function randomBoardsOff() {
  var sh = SpreadsheetApp.getActiveSpreadsheet().getSheetByName(BOARDS_SHEET);
  if (!sh) throw new Error('Run setupBoards first');
  sh.getRange('B2').setValue('No');
  SpreadsheetApp.getActiveSpreadsheet().toast('Random boards are off. Overrides still show.', 'Boards', 8);
}
