// Construit un .docx à partir d'une spec JSON : {title, subtitle, blocks:[...]}
// blocs : {h1|h2|h3:"..."} {p:"...", bold, color, size} {box:["ligne",...]} {label:"..."}
//         {bullets:["..."]} {table:{cols:[w...], head:[...], rows:[[...]]}} {pagebreak:true}
const fs = require('fs');
const D = require('docx');
const { Document, Packer, Paragraph, TextRun, HeadingLevel, ShadingType, BorderStyle, AlignmentType,
  PageBreak, Table, TableRow, TableCell, WidthType, LevelFormat, Footer, PageNumber } = D;
const AR = /[؀-ۿ]/;
const FONT = { ascii: 'Arial', hAnsi: 'Arial', cs: 'Arial' };
const isRtl = t => { const m = (t || '').match(/[A-Za-zÀ-ɏ؀-ۿ]/); return !!m && AR.test(m[0]); };
const BOX = { type: ShadingType.CLEAR, fill: 'F5F1EA', color: 'auto' };
function para(t, o = {}) {
  const rtl = isRtl(t);
  return new Paragraph({
    bidirectional: rtl, alignment: rtl ? AlignmentType.START : AlignmentType.LEFT,
    heading: o.heading, keepNext: o.keepNext,
    shading: o.box ? BOX : undefined,
    border: o.box ? { left: { style: BorderStyle.SINGLE, size: 12, color: 'C8102E', space: 8 } } : undefined,
    indent: o.box ? { left: 200, right: 200 } : undefined,
    numbering: o.bullet ? { reference: 'bul', level: 0 } : undefined,
    spacing: { after: o.after ?? 60, line: o.line },
    children: [new TextRun({ text: t || ' ', rightToLeft: rtl, font: FONT, size: o.size, bold: o.bold, color: o.color, italics: o.italics })],
  });
}
function cell(t, w, head) {
  return new TableCell({ width: { size: w, type: WidthType.DXA },
    shading: head ? { type: ShadingType.CLEAR, fill: 'EDE6DA', color: 'auto' } : undefined,
    margins: { top: 60, bottom: 60, left: 100, right: 100 },
    children: String(t).split('\n').map(l => para(l, { size: 18, bold: head, after: 0 })) });
}
function build(spec) {
  const ch = [];
  ch.push(new Paragraph({ heading: HeadingLevel.TITLE, children: [new TextRun({ text: spec.title, font: FONT })] }));
  if (spec.subtitle) ch.push(para(spec.subtitle, { color: '666666', after: 200 }));
  for (const b of spec.blocks) {
    if (b.pagebreak) ch.push(new Paragraph({ children: [new PageBreak()] }));
    else if (b.h1) ch.push(para(b.h1, { heading: HeadingLevel.HEADING_1 }));
    else if (b.h2) ch.push(para(b.h2, { heading: HeadingLevel.HEADING_2 }));
    else if (b.h3) ch.push(para(b.h3, { heading: HeadingLevel.HEADING_3 }));
    else if (b.label) ch.push(new Paragraph({ spacing: { before: 160, after: 60 }, keepNext: true,
      children: [new TextRun({ text: b.label, bold: true, font: FONT, size: 18, color: '7A7A7A', allCaps: true })] }));
    else if (b.box) b.box.forEach(l => ch.push(para(l, { box: true, after: 0, size: b.size })));
    else if (b.bullets) b.bullets.forEach(l => ch.push(para(l, { bullet: true, after: 40 })));
    else if (b.table) {
      const tw = b.table.cols.reduce((a, c) => a + c, 0);
      const rows = [new TableRow({ tableHeader: true, children: b.table.head.map((h, i) => cell(h, b.table.cols[i], true)) })]
        .concat(b.table.rows.map(r => new TableRow({ cantSplit: true, children: r.map((c, i) => cell(c, b.table.cols[i])) })));
      ch.push(new Table({ width: { size: tw, type: WidthType.DXA }, columnWidths: b.table.cols, rows }));
      ch.push(para('', { after: 80 }));
    }
    else if (b.p !== undefined) ch.push(para(b.p, b));
  }
  return new Document({
    numbering: { config: [{ reference: 'bul', levels: [{ level: 0, format: LevelFormat.BULLET, text: '•', alignment: AlignmentType.LEFT,
      style: { paragraph: { indent: { left: 500, hanging: 260 } } } }] }] },
    styles: {
      default: { document: { run: { font: 'Arial', size: 21 } } },
      paragraphStyles: [
        { id: 'Title', name: 'Title', basedOn: 'Normal', run: { font: 'Arial', size: 40, bold: true, color: '1F1F1F' }, paragraph: { spacing: { before: 0, after: 120 }, keepNext: true } },
        { id: 'Heading1', name: 'Heading 1', basedOn: 'Normal', next: 'Normal', run: { font: 'Arial', size: 30, bold: true, color: 'C8102E' }, paragraph: { spacing: { before: 120, after: 100 }, keepNext: true, outlineLevel: 0 } },
        { id: 'Heading2', name: 'Heading 2', basedOn: 'Normal', next: 'Normal', run: { font: 'Arial', size: 25, bold: true }, paragraph: { spacing: { before: 200, after: 80 }, keepNext: true, outlineLevel: 1 } },
        { id: 'Heading3', name: 'Heading 3', basedOn: 'Normal', next: 'Normal', run: { font: 'Arial', size: 22, bold: true, color: '444444' }, paragraph: { spacing: { before: 160, after: 60 }, keepNext: true, outlineLevel: 2 } },
      ],
    },
    sections: [{ properties: { page: { margin: { top: 1134, bottom: 1134, left: 1134, right: 1134 } } },
      footers: { default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.CENTER,
        children: [new TextRun({ font: FONT, size: 16, color: '999999', children: [spec.footer || 'OULBIG', ' · ', PageNumber.CURRENT] })] })] }) },
      children: ch }],
  });
}
const spec = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
Packer.toBuffer(build(spec)).then(b => fs.writeFileSync(process.argv[3], b));
