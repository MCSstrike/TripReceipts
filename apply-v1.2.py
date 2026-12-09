from pathlib import Path
import re
p=Path("TripReceiptsAndroid/app/src/main/java/uk/layerworks/tripreceipts")
def edit(name, edits):
 f=p/name
 s=f.read_text()
 for a,b in edits:
  if s.count(a)!=1: raise RuntimeError(f"{name}: expected one match for {a[:45]!r}, got {s.count(a)}")
  s=s.replace(a,b,1)
 f.write_text(s)
edit("MainActivity.kt",[
 ('LengthFilter(3)','LengthFilter(40)'),
 ('LengthFilter(3)','LengthFilter(40)'),
 ('DEFAULT LOCAL CURRENCY (ISO CODE)','DEFAULT CURRENCY OR UNIT'),
 ('val code = currency.text.toString().trim().uppercase(Locale.ROOT)','val code = currency.text.toString().trim()'),
 ('Use a 3-letter currency code','Enter a currency or unit (up to 40 characters)'),
 ('entry("EUR", "EUR", false)','entry("EUR or Miles", "EUR", false)'),
 ('entry("EUR / USD / JPY"','entry("EUR / USD / Miles"'),
 ('LOCAL CURRENCY CODE','LOCAL CURRENCY OR UNIT'),
 ('val gbp = entry("0.00"','val gbp = entry("Optional"'),
 ('COST IN GBP (£) — ENTER MANUALLY','COST IN GBP (£) — OPTIONAL'),
 ('GBP is never calculated from the local amount.','Leave GBP blank if not known. No automatic conversion.'),
 ('val localCode = code.text.toString().trim().uppercase(Locale.ROOT)','val localCode = code.text.toString().trim()'),
 ('val b = parseAmount(gbp.text.toString())','val gbpText = gbp.text.toString().trim()\n                val b = if (gbpText.isEmpty()) null else parseAmount(gbpText)'),
 ('Enter a 3-letter code','Enter a currency or unit (up to 40 characters)'),
 ('b == null -> { gbp.error = "Enter GBP manually"','gbpText.isNotEmpty() && b == null -> { gbp.error = "Enter a valid GBP amount or leave blank"'),
 ('gbpAmount = b.toPlainString()','gbpAmount = b?.toPlainString() ?: ""'),
 ('saved.gbpAmount = b.toPlainString()','saved.gbpAmount = b?.toPlainString() ?: ""'),
 ("s.length == 3 && s.all { it in 'A'..'Z' }","s.isNotBlank() && s.length <= 40"),
 ('add(textCol, tv("${receipt.localCode} ${money(receipt.localValue())}     £${money(receipt.gbpValue())}",','val gbpLabel = if (receipt.gbpAmount.isBlank()) "GBP not entered" else "£${money(receipt.gbpValue())}"\n            add(textCol, tv("${receipt.localCode} ${money(receipt.localValue())}     $gbpLabel",'),
 ('add(stats, tv("${trip.receipts.size} receipts recorded", 13f, muted), top = 3)','add(stats, tv("${trip.receipts.size} receipts recorded", 13f, muted), top = 3)\n        val missingGbp = trip.receipts.count { it.gbpAmount.isBlank() }\n        if (missingGbp > 0) add(stats, tv("$missingGbp receipts have no GBP value", 12f, muted), top = 5)')
])
edit("TripExporter.kt",[
 ('val gbp: BigDecimal,','val gbp: BigDecimal?,'),
 ('receipt.localCode, receipt.localValue(), receipt.gbpValue(), imageName','receipt.localCode, receipt.localValue(), receipt.gbpAmount.toBigDecimalOrNull(), imageName'),
 ('r.gbp.toPlainString()','r.gbp?.toPlainString() ?: ""'),
 ('acc + it.gbp','acc + (it.gbp ?: BigDecimal.ZERO)'),
 ('cs += num("G$rn", r.gbp, moneyStyle)','if (r.gbp != null) cs += num("G$rn", r.gbp, moneyStyle)'),
 ('a + r.gbp','a + (r.gbp ?: BigDecimal.ZERO)'),
 ('a + r.gbp','a + (r.gbp ?: BigDecimal.ZERO)'),
 ('Total spent (GBP)','Total entered (GBP)'),
 ('sb.append(line(5, inline("A5", "Total entered (GBP)", 7) + gbpFormula, 26))','sb.append(line(5, inline("A5", "Total entered (GBP)", 7) + gbpFormula, 26))\n        val missing = rows.count { it.gbp == null }\n        sb.append(line(6, inline("A6", "Missing GBP entries", 7) + num("B6", BigDecimal(missing), 3), 24))')
])
b=Path("TripReceiptsAndroid/app/build.gradle.kts")
s=b.read_text()
s=re.sub(r'versionCode = \d+', 'versionCode = 3',s)
s=re.sub(r'versionName = "[^"]+"','versionName = "1.2.0"',s)
b.write_text(s)
print("v1.2 source patched")
