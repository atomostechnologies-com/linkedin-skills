/* Browser and Node port of shared/scripts/check_draft.py. The two must give the
   same result for the same text and the same tells.json; tests/test_parity.py checks it. */
(function (root) {
  'use strict';

  var SENTENCE_RE = /[^.!?\n]+[.!?]*/g;
  var HAS_ALNUM_RE = /[A-Za-z0-9]/;
  var EMOJI_RE = /[\u{1F300}-\u{1FAFF}\u2600-\u27BF]/gu;
  var STYLED_RE = /[\u{1D400}-\u{1D7FF}]/gu;
  var HASHTAG_RE = /(?:^|\s)#[A-Za-z0-9_]+/g;
  var URL_RE = /https?:\/\/\S+/g;
  var PARA_SPLIT_RE = /\n[ \t]*\n/;
  var EM_DASH_RE = /\u2014| -- /g;
  var LEADING_RE = /^[.!?\s]+/;

  function normalise(text) {
    return text.replace(/\r\n/g, '\n').replace(/\r/g, '\n').replace(/\u00a0/g, ' ')
      .replace(/[\u2018\u2019]/g, "'").replace(/[\u201c\u201d]/g, '"').trim();
  }
  function count(re, text) { var m = text.match(re); return m ? m.length : 0; }
  function words(text) { var t = text.trim(); return t ? t.split(/\s+/).length : 0; }
  function sentences(text) {
    return (text.match(SENTENCE_RE) || []).map(function (s) { return s.trim(); })
      .filter(function (s) { return HAS_ALNUM_RE.test(s); });
  }
  function round1(x) { return Math.round((x + 1e-9) * 10) / 10; }
  function tidy(hit) { return hit.replace(LEADING_RE, '').split(/\s+/).filter(Boolean).join(' ').slice(0, 70); }

  function scan(text, entries, type, weight) {
    var found = [];
    entries.forEach(function (entry) {
      var re = new RegExp(entry.re, 'g' + (entry.flags || ''));
      var hits = Array.from(text.matchAll(re), function (m) { return m[0]; });
      if (hits.length) {
        found.push({ type: type, label: entry.label, count: hits.length, weight: weight,
                     examples: hits.slice(0, 3).map(tidy) });
      }
    });
    return found;
  }

  function analyse(raw, kind, rules) {
    kind = kind || 'post';
    if (!(kind in rules.limits)) throw new Error('unknown kind: ' + kind);
    var w = rules.weights;
    var text = normalise(raw);

    var nWords = words(text);
    var paragraphs = text.split(PARA_SPLIT_RE).filter(function (p) { return p.trim(); });
    var sents = sentences(text);
    var lengths = sents.map(words);
    var mean = lengths.length ? lengths.reduce(function (a, b) { return a + b; }, 0) / lengths.length : 0;
    var spread = lengths.length
      ? Math.sqrt(lengths.reduce(function (a, n) { return a + (n - mean) * (n - mean); }, 0) / lengths.length) : 0;

    var findings = []
      .concat(scan(text, rules.words, 'word', w.word))
      .concat(scan(text, rules.phrases, 'phrase', w.phrase))
      .concat(scan(text, rules.patterns, 'pattern', w.pattern));

    var emDashes = count(EM_DASH_RE, text);
    if (emDashes) findings.push({ type: 'structure', label: 'em dashes', count: emDashes, weight: w.em_dash, examples: [] });
    if (count(STYLED_RE, text)) findings.push({ type: 'structure', label: 'bold or italic Unicode letters', count: 1, weight: w.styled_text, examples: [] });
    var single = paragraphs.filter(function (p) { return sentences(p).length <= 1; }).length;
    var oneLineRatio = paragraphs.length ? single / paragraphs.length : 0;
    if (paragraphs.length >= 6 && oneLineRatio >= 0.85) findings.push({ type: 'structure', label: 'every paragraph is one line', count: 1, weight: w.one_line_paragraphs, examples: [] });
    if (sents.length >= 6 && spread < 2.5) findings.push({ type: 'structure', label: 'sentences are all about the same length', count: 1, weight: w.even_rhythm, examples: [] });

    findings.sort(function (a, b) {
      var d = b.weight * b.count - a.weight * a.count;
      return d !== 0 ? d : (a.label < b.label ? -1 : a.label > b.label ? 1 : 0);
    });
    var points = findings.reduce(function (a, f) { return a + f.weight * f.count; }, 0);
    var density = round1(points * 100 / Math.max(nWords, 40));
    var band = density < rules.bands.clean_below ? 'clean' : (density >= rules.bands.heavy_from ? 'heavy' : 'some');

    var limit = rules.limits[kind];
    var firstLine = text ? text.split('\n', 1)[0].trim() : '';
    var result = {
      kind: kind, chars: text.length, limit: limit, remaining: limit - text.length,
      over_limit: text.length > limit, words: nWords, paragraphs: paragraphs.length,
      sentences: sents.length, sentence_words_mean: round1(mean), sentence_words_spread: round1(spread),
      first_line: firstLine, first_line_chars: firstLine.length,
      hashtags: count(HASHTAG_RE, text), emojis: count(EMOJI_RE, text), links: count(URL_RE, text),
      em_dashes: emDashes, findings: findings, points: points, density: density, band: band
    };
    if (kind === 'post' || kind === 'about') {
      var flat = Array.from(text.split(/\s+/).filter(Boolean).join(' '));
      result.fold = {};
      Object.keys(rules.fold).forEach(function (name) { result.fold[name] = flat.slice(0, rules.fold[name]).join(''); });
    }
    return result;
  }

  /* Where each flagged pattern sits in the normalised text, for highlighting. Page only. */
  function marks(raw, rules) {
    var text = normalise(raw), spans = [];
    var rank = { pattern: 3, phrase: 2, word: 1, structure: 1 };
    [['words', 'word'], ['phrases', 'phrase'], ['patterns', 'pattern']].forEach(function (pair) {
      rules[pair[0]].forEach(function (entry) {
        var re = new RegExp(entry.re, 'g' + (entry.flags || ''));
        Array.from(text.matchAll(re)).forEach(function (m) {
          var lead = (m[0].match(LEADING_RE) || [''])[0].length;
          spans.push({ start: m.index + lead, end: m.index + m[0].length, type: pair[1], label: entry.label });
        });
      });
    });
    Array.from(text.matchAll(EM_DASH_RE)).forEach(function (m) {
      spans.push({ start: m.index, end: m.index + m[0].length, type: 'structure', label: 'em dash' });
    });
    spans.sort(function (a, b) { return rank[b.type] - rank[a.type] || a.start - b.start; });
    var kept = [];
    spans.forEach(function (s) {
      if (s.end > s.start && !kept.some(function (k) { return s.start < k.end && k.start < s.end; })) kept.push(s);
    });
    kept.sort(function (a, b) { return a.start - b.start; });
    return { text: text, spans: kept };
  }

  var api = { analyse: analyse, normalise: normalise, marks: marks };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  else root.DraftChecker = api;
})(typeof self !== 'undefined' ? self : this);
