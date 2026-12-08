/** @OnlyCurrentDoc */
/**
 * Cheers Monday Sheet - AUTOMATION (5 Dec 2026).
 * KEEP this script in the Sheet's Apps Script project. Unlike the one-off update scripts, syncAutomation()
 * runs every day from a trigger that setupAutomation() creates.
 *
 * What it makes automatic (everything reads the CSVs the weekly update publishes to reports/ on GitHub):
 *   - Stats Feed tab: imports player_stats.csv, sheet_teams.csv, sheet_schedule.csv, rule_status.csv and waiting_matches.csv
 *     (every scheduled match with no DartConnect result: Waiting, or Overdue after 10 days; it drops off by itself once the result is in).
 *   - Players: Team, 3DA, MPR and Legs played look themselves up by player name. The typed numbers move to
 *     columns M:P as a fallback in case the feed can't be read. Entered 3DA/MPR (J:L) are not touched.
 *   - Players: a new player or sub in the weekly stats gets a row added automatically (daily job).
 *   - Teams: team names, captains, other regulars and subs follow teams.json (typed values kept as fallback).
 *   - Handicap: Date and Round/Week show the next scheduled league night.
 *   - How It Works: "(... awaiting committee approval)" for Handicap v2 and Scoring v2 reads source/data/rule_status.json.
 *   - Settings H10: when the daily job last ran, so a stalled job is easy to spot.
 * Still typed by you, by design: the Bar Card picks and lineup, the Makeups tab (now only for a new date, or Forfeit/Dropped),
 * and entered 3DA/MPR for a brand-new player with no league stats.
 *
 * Safe to run before or after the CSVs are on GitHub (fallbacks show until then) and safe to run again.
 *
 * HOW TO RUN: Extensions > Apps Script, + next to Files > Script, name it "automation", paste this file, Save,
 * choose "setupAutomation", Run (approve the permission prompt once: it lets the script add the daily trigger).
 * Then check View > Logs. Don't delete the file afterwards.
 */
var FEED_URL = 'https://raw.githubusercontent.com/kzeitz/cheers-bar-card/main/reports/';
var FEED_ = "'Stats Feed'!";

function esc_(s) { return String(s).replace(/"/g, '""'); }
function lit_(v) { return typeof v === 'number' ? String(v) : '"' + esc_(v) + '"'; }

function feedLoaded_(ss) {
  var f = ss.getSheetByName('Stats Feed');
  if (!f) return false;
  var a = String(f.getRange('A2').getDisplayValue());
  return a !== '' && a.charAt(0) !== '#' && a.indexOf('Loading') !== 0;
}

/** Players row r: Team, 3DA, MPR, Legs played look up from the feed; the typed numbers sit in P, M, N, O as fallback. */
function linkPlayerRow_(pl, r) {
  var look = function (col) { return "VLOOKUP($A" + r + "," + FEED_ + "$A:$F," + col + ",FALSE)"; };
  pl.getRange(r, 2).setFormula('=IFERROR(IF(' + look(6) + '="",P' + r + ',' + look(6) + '),P' + r + ')');
  pl.getRange(r, 3).setFormula('=IFERROR(' + look(2) + ',M' + r + ')');
  pl.getRange(r, 4).setFormula('=IFERROR(' + look(3) + ',N' + r + ')');
  pl.getRange(r, 8).setFormula('=IFERROR(' + look(4) + ',O' + r + ')');
  pl.getRange(r, 2).setFontColor('#000000'); pl.getRange(r, 3).setFontColor('#000000');
  pl.getRange(r, 4).setFontColor('#000000'); pl.getRange(r, 8).setFontColor('#000000');
  pl.getRangeList(['M' + r, 'N' + r, 'O' + r, 'P' + r]).setFontColor('#0000FF');
}

/** Teams row r (5..20): the k-th roster team from the feed, typed value as fallback; also the subs column. */
function linkTeamRow_(tm, r, typed) {
  var k = r - 4, H = FEED_ + '$H$2:$H';
  var guard = 'IF(AND(COUNTA(' + H + ')>0,COUNTIF(' + H + ',"roster")<' + k + '),"",';
  var pick = function (col) { return 'IFERROR(INDEX(FILTER(' + FEED_ + '$' + col + '$2:$' + col + ',' + H + '="roster"),' + k + '),'; };
  tm.getRange(r, 1).setFormula('=' + guard + pick('I') + lit_(typed[0]) + '))');
  tm.getRange(r, 2).setFormula('=' + guard + pick('J') + lit_(typed[1]) + '))');
  tm.getRange(r, 3).setFormula('=' + guard + pick('K') + lit_(typed[2]) + '))');
}
function linkSubRow_(tm, r, typed) {
  var k = r - 4, H = FEED_ + '$H$2:$H';
  tm.getRange(r, 6).setFormula('=IF(AND(COUNTA(' + H + ')>0,COUNTIF(' + H + ',"sub")<' + k + '),"",IFERROR(INDEX(FILTER(' +
    FEED_ + '$J$2:$J,' + H + '="sub"),' + k + '),' + lit_(typed) + '))');
}

function setupAutomation() {
  var ss = SpreadsheetApp.getActiveSpreadsheet(), n = { players: 0, teams: 0, subs: 0, status: 0, handicap: 0 };
  var pl = ss.getSheetByName('Players'), tm = ss.getSheetByName('Teams'), ha = ss.getSheetByName('Handicap'),
      hw = ss.getSheetByName('How It Works');
  if (!pl || !tm || !ha || !hw) throw new Error('Players, Teams, Handicap or How It Works tab not found');

  // 1. Stats Feed: five imports side by side (each CSV only grows downward)
  var feed = ss.getSheetByName('Stats Feed') || ss.insertSheet('Stats Feed');
  if (feed.getMaxColumns() < 29) feed.insertColumnsAfter(feed.getMaxColumns(), 29 - feed.getMaxColumns());   // waiting_matches.csv fills X:AC
  var feeds = [['A1', 'player_stats.csv'], ['H1', 'sheet_teams.csv'], ['M1', 'sheet_schedule.csv'], ['P1', 'rule_status.csv'], ['X1', 'waiting_matches.csv']];
  feeds.forEach(function (f) {
    feed.getRange(f[0]).setFormula('=IMPORTDATA("' + FEED_URL + f[1] + '")');
    feed.getRange(f[0]).setNote('Read automatically from reports/' + f[1] + ' on GitHub, written by the weekly update. Don\'t type here.');
  });
  feed.setTabColor('#999999');
  SpreadsheetApp.flush();

  // 2. Players: fallbacks M:P, then link every named row
  pl.getRange('M4:P4').setValues([['Fallback 3DA', 'Fallback MPR', 'Fallback legs', 'Fallback team']]);
  pl.getRange('J4').copyTo(pl.getRange('M4:P4'), SpreadsheetApp.CopyPasteType.PASTE_FORMAT, false);
  pl.getRange('M4').setNote('Last typed numbers for this player (columns M to P). Used only if the Stats Feed tab can\'t be read. Not updated automatically.');
  for (var r = 5; r <= 40; r++) {
    if (!pl.getRange(r, 1).getValue()) continue;
    [[3, 13], [4, 14], [8, 15], [2, 16]].forEach(function (c) {
      var cell = pl.getRange(r, c[0]), fb = pl.getRange(r, c[1]);
      if (!cell.getFormula() && fb.getValue() === '') fb.setValue(cell.getValue());     // capture the typed value once
    });
    linkPlayerRow_(pl, r); n.players++;
  }

  // 3. Teams: link rows that hold a team (typed values become the fallback), and the subs list
  for (var t = 5; t <= 20; t++) {
    if (tm.getRange(t, 1).getValue() !== '' && !tm.getRange(t, 1).getFormula()) {
      linkTeamRow_(tm, t, [tm.getRange(t, 1).getValue(), tm.getRange(t, 2).getValue(), tm.getRange(t, 3).getValue()]); n.teams++;
    }
    if (!tm.getRange(t, 6).getFormula()) { linkSubRow_(tm, t, tm.getRange(t, 6).getValue()); n.subs++; }
  }

  // 4. Handicap: Date and Round/Week = the next scheduled night (display only; nothing else reads them)
  var N = FEED_ + '$N$2:$N', M = FEED_ + '$M$2:$M';
  if (!ha.getRange('B3').getFormula()) {
    var fbDate = String(ha.getRange('B3').getDisplayValue()), fbWeek = ha.getRange('D3').getValue();
    ha.getRange('B3').setFormula('=IFERROR(IF(COUNTA(' + N + ')=0,' + lit_(fbDate) + ',IF(COUNTIF(' + N + ',">="&TODAY())=0,"",TEXT(MINIFS(' +
      N + ',' + N + ',">="&TODAY()),"yyyy-mm-dd"))),' + lit_(fbDate) + ')');
    ha.getRange('D3').setFormula('=IFERROR(IF(B3="","",INDEX(' + M + ',MATCH(DATEVALUE(B3),' + N + ',0))),' + lit_(fbWeek) + ')');
    ha.getRange('B3').setFontColor('#000000'); ha.getRange('D3').setFontColor('#000000');
    n.handicap = 2;
  }

  // 5. How It Works: rule status from the feed
  var last = hw.getLastRow();
  for (var q = 1; q <= last; q++) {
    var cell = hw.getRange(q, 2);
    if (cell.getFormula()) continue;
    var m = String(cell.getValue()).match(/^(Handicap v2|Scoring v2) \(in use from ([^,)]+), [^)]*\)\. ([\s\S]*)$/);
    if (!m) continue;
    cell.setFormula('="' + m[1] + ' (in use from ' + esc_(m[2]) + ', "&IFERROR(VLOOKUP("' + m[1] + '",' + FEED_ + '$P:$Q,2,FALSE),"awaiting committee approval")&"). ' + esc_(m[3]) + '"');
    n.status++;
  }

  // 6. Daily job, then run it once
  var has = ScriptApp.getProjectTriggers().some(function (g) { return g.getHandlerFunction() === 'syncAutomation'; });
  if (!has) ScriptApp.newTrigger('syncAutomation').timeBased().everyDays(1).atHour(7).create();
  syncAutomation();

  if (typeof protectAll === 'function') protectAll();
  var ok = feedLoaded_(ss);
  Logger.log('Players rows linked: ' + n.players + ' | Teams rows: ' + n.teams + ' | Sub rows: ' + n.subs + ' | Handicap cells: ' + n.handicap +
    ' | Status cells: ' + n.status + ' | daily trigger: ' + (has ? 'already there' : 'created') + ' | feed ' + (ok ? 'loaded' : 'NOT loaded yet'));
  ss.toast('Players ' + n.players + ' (expected 23), Teams ' + n.teams + ' (11), Subs ' + n.subs + ' (16), Handicap ' + n.handicap + ' (2), Status ' + n.status +
    ' (2); feed ' + (ok ? 'loaded' : 'not loaded yet'), 'Automation set up', 20);
}

/** Runs daily: adds Players rows for new players, extends Teams for new teams, and stamps Settings H10. */
function syncAutomation() {
  var ss = SpreadsheetApp.getActiveSpreadsheet(), pl = ss.getSheetByName('Players'), tm = ss.getSheetByName('Teams'),
      st = ss.getSheetByName('Settings'), feed = ss.getSheetByName('Stats Feed'), addedP = 0, addedT = 0, result;
  if (!pl || !tm || !feed || !feedLoaded_(ss)) {
    result = 'feed not loaded; nothing changed';
  } else {
    // new players
    var have = {}, blank = [];
    for (var r = 5; r <= 40; r++) { var a = String(pl.getRange(r, 1).getValue()); if (a) have[a] = true; else blank.push(r); }
    var names = feed.getRange('A2:A' + feed.getLastRow()).getDisplayValues().map(function (x) { return String(x[0]); })
      .filter(function (x) { return x && x.charAt(0) !== '#'; });
    var full = false;
    names.forEach(function (nm) {
      if (have[nm]) return;
      if (!blank.length) { full = true; return; }
      var row = blank.shift();
      pl.getRange(5, 1, 1, 16).copyTo(pl.getRange(row, 1, 1, 16), SpreadsheetApp.CopyPasteType.PASTE_FORMAT, false);
      pl.getRange(row, 1).setValue(nm);
      linkPlayerRow_(pl, row); have[nm] = true; addedP++;
      Logger.log('Added player ' + nm + ' at Players row ' + row);
    });
    // new teams
    var kinds = feed.getRange('H2:H' + feed.getLastRow()).getValues().map(function (x) { return x[0]; });
    var rosters = kinds.filter(function (x) { return x === 'roster'; }).length;
    for (var t = 5; t <= Math.min(20, 4 + rosters); t++) {
      if (!tm.getRange(t, 1).getFormula()) {
        linkTeamRow_(tm, t, ['', '', '']);
        if (!tm.getRange(t, 4).getFormula()) tm.getRange(t, 4).setFormula('=IF(A' + t + '="","",B' + t + '&IF(C' + t + '<>"","; "&C' + t + ',""))');
        addedT++; Logger.log('Linked Teams row ' + t);
      }
    }
    result = 'added ' + addedP + ' player(s), ' + addedT + ' team row(s)' + (full ? '; PLAYERS TAB FULL (row 40), add rows' : '');
  }
  if (st && (!st.getRange('G10').getValue() || st.getRange('G10').getValue() === 'Last Sheet automation check')) {
    st.getRange('G10').setValue('Last Sheet automation check');
    st.getRange('H10').setValue(new Date()).setNumberFormat('d mmm yyyy h:mm AM/PM');
    st.getRange('I10').setValue(result);
  }
  Logger.log('syncAutomation: ' + result);
}
