<#
.SYNOPSIS
  Refreshes the demo site from the artboards in the main shaw-plugin-dashboard checkout.

.DESCRIPTION
  Copies four artboard pages (the shell's boards are one page, shell.html), their shared assets and support.js into this folder, then patches
  them for the demo:
    - each page loads demo-nav.js, which makes the Shaw and Partners logo go back to mock-index.html;
    - the artboards link to each other by file name (the two advisor pages do), so each such link
      is pointed at that page's demo name from $pages;
    - each page gets its browser-tab title from $titles below (an artboard's own <title>, if any, is dropped);
    - stylesheet links into the design project's _ds/<system>/tokens/ folder are pointed at assets/ds/,
      which holds the same files;
    - support.js lets a page's setting come from the address, e.g. advisor.html?seat=SM%20%C2%B7%20all%20advisors,
      and exposes window.__demoRefresh, which re-reads the address without reloading, so a page
      keeps the view it is on when demo-nav.js changes a setting.
  Artboards a page imports (<dc-import name="X">, found by reading the pages) are copied under their
  own names, with the same rewrites; one no page imports any more is removed from this folder.
  Works with the designer's 13-page layout and with the 9-page one (rows K8, K9, B127, Q26): the four
  pages in $pages are kept in both.
  index.html, mock-index.html and demo-nav.js are maintained by hand and are not touched.

  Run it, check the pages locally, then commit and push. Vercel deploys on push.

.EXAMPLE
  .\sync-artboards.ps1
  .\sync-artboards.ps1 -Source D:\repos\shaw-plugin-dashboard\docs\design\artboards
#>
param(
  [string]$Source = (Join-Path $PSScriptRoot '..\shaw-plugin-dashboard\docs\design\artboards')
)
$ErrorActionPreference = 'Stop'
$Source = (Resolve-Path $Source).Path
$Out = $PSScriptRoot
$utf8 = New-Object System.Text.UTF8Encoding($false)

# Demo page name -> artboard file, relative to $Source
$pages = [ordered]@{
  'shell.html'              = 'shell\shell.dc.html'
  'portfolio-services.html' = 'ofa\ofa-portfolio-services.dc.html'
  'advisor.html'            = 'ofa\ofa-advisor-dashboard.dc.html'
  'compliance.html'         = 'ofa\ofa-compliance-dashboard.dc.html'
}

# Demo page name -> browser-tab title. Muhammed's own names; edit here, not in the page.
$titles = @{
  'shell.html'              = 'Shaw Portal - Component Library'
  'portfolio-services.html' = 'Shaw Portal - Portfolio Services Dashboard'
  'advisor.html'            = 'Shaw Portal - Advisor Dashboard'
  'compliance.html'         = 'Shaw Portal - Compliance Dashboard'
}

function Replace-Once([string]$text, [string]$find, [string]$with, [string]$what) {
  $n = ([regex]::Matches($text, [regex]::Escape($find))).Count
  if ($n -ne 1) { throw "$what : expected one match for '$find', found $n. The artboard changed shape; update this script." }
  return $text.Replace($find, $with)
}

# Shared assets: the ofa folder's set, then the shell folder's on top (its imagery and logo; the files
# both folders have are identical).
$assets = Join-Path $Out 'assets'
if (Test-Path $assets) { Remove-Item $assets -Recurse -Force }
Copy-Item (Join-Path $Source 'ofa\assets') $assets -Recurse
Copy-Item (Join-Path $Source 'shell\assets\*') $assets -Recurse -Force

# support.js, with the address-bar settings patch
$s = [IO.File]::ReadAllText((Join-Path $Source 'ofa\support.js'), $utf8)
$s = Replace-Once $s 'return h(Root, { ...defaults, ...entry.propOverrides || {} });' (
  'window.__demoRefresh = () => entry.subs.forEach((f) => f());' + "`n" +
  '      const fromUrl = {}; new URLSearchParams(location.search).forEach((v, k) => { if (entry.propsMeta && k in entry.propsMeta) fromUrl[k] = v; });' + "`n" +
  '      return h(Root, { ...defaults, ...entry.propOverrides || {}, ...fromUrl });') 'support.js'
[IO.File]::WriteAllText((Join-Path $Out 'support.js'), $s, $utf8)

foreach ($name in $pages.Keys) {
  $from = Join-Path $Source $pages[$name]
  $p = [IO.File]::ReadAllText($from, $utf8)
  # An artboard that carries its own <title> (shell.dc.html does) loses it: the demo's title from $titles is the one shown.
  $p = [regex]::Replace($p, '\s*<title>[^<]*</title>', '')
  $p = Replace-Once $p '<script src="./support.js"></script>' ('<script src="./support.js"></script>' + "`n" + '<script src="./demo-nav.js"></script>' + "`n" + '<title>' + $titles[$name] + '</title>') $name
  # The designer's pages link their tokens from the design project's _ds folder; the same files are in assets/ds.
  # A page that links the whole system (styles.css) gets the token files the demo has, and the system's
  # component bundle is dropped: the pages draw their own markup and do not use it.
  $p = [regex]::Replace($p, '<link rel="stylesheet" href="_ds/[^/"]+/styles\.css">', (
    @('roboto', 'material-symbols', 'colors', 'app', 'app-specimen') | ForEach-Object { '<link rel="stylesheet" href="assets/ds/' + $_ + '.css">' }) -join "`n  ")
  $p = [regex]::Replace($p, '\s*<script src="_ds/[^/"]+/_ds_bundle\.js"></script>', '')
  $p = [regex]::Replace($p, '_ds/[^/"]+/tokens/(app-fonts/)?', 'assets/ds/')
  if ($p -match '_ds/') { throw "$name : still links the design project's _ds folder, which the demo does not have. Update this script." }
  # Links between artboards use the artboard file names; the demo serves them under its own names.
  foreach ($k in $pages.Keys) { $p = $p.Replace((Split-Path $pages[$k] -Leaf), $k) }
  [IO.File]::WriteAllText((Join-Path $Out $name), $p, $utf8)
  Write-Host ("{0,-24} <- {1}" -f $name, $pages[$name])
}

# Artboards a page pulls in with <dc-import name="X">. support.js fetches ./X.dc.html, so these keep
# their own file names; they get the same _ds and page-link rewrites, but no demo-nav.js or title.
# The list is read from the pages themselves (and from what those imports import), not kept by hand:
# the designer's restructure (rows K8, K9, B127, Q26) folds Advisor-Portfolio into
# ofa-advisor-dashboard, so the import goes away with it, and a new one is picked up the same way.
# An import that names a file the main checkout does not have stops the run.
$imports = [System.Collections.Generic.List[string]]::new()
$queue = [System.Collections.Generic.Queue[string]]::new()
foreach ($rel in $pages.Values) { $queue.Enqueue($rel) }
while ($queue.Count -gt 0) {
  $rel = $queue.Dequeue()
  $dir = Split-Path $rel -Parent
  $text = [IO.File]::ReadAllText((Join-Path $Source $rel), $utf8)
  foreach ($m in [regex]::Matches($text, '<dc-import\s+name="([^"]+)"')) {
    $dep = Join-Path $dir ($m.Groups[1].Value + '.dc.html')
    if ($imports.Contains($dep)) { continue }
    if (-not (Test-Path (Join-Path $Source $dep))) { throw "$rel imports '$($m.Groups[1].Value)', but $dep is not in $Source. Sync the artboards first." }
    $imports.Add($dep)
    $queue.Enqueue($dep)
  }
}
# A page the demo copied as an import before, and no page imports now, is removed.
$keep = @($imports | ForEach-Object { Split-Path $_ -Leaf })
Get-ChildItem $Out -Filter '*.dc.html' -File | Where-Object { $keep -notcontains $_.Name } | ForEach-Object {
  Remove-Item $_.FullName
  Write-Host ("{0,-24} removed (no page imports it now)" -f $_.Name)
}
foreach ($rel in $imports) {
  $leaf = Split-Path $rel -Leaf
  $p = [IO.File]::ReadAllText((Join-Path $Source $rel), $utf8)
  $p = [regex]::Replace($p, '_ds/[^/"]+/tokens/(app-fonts/)?', 'assets/ds/')
  if ($p -match '_ds/') { throw "$leaf : still links the design project's _ds folder, which the demo does not have. Update this script." }
  foreach ($k in $pages.Keys) { $p = $p.Replace((Split-Path $pages[$k] -Leaf), $k) }
  [IO.File]::WriteAllText((Join-Path $Out $leaf), $p, $utf8)
  Write-Host ("{0,-24} <- {1} (imported)" -f $leaf, $rel)
}
Write-Host 'Done. Check the pages locally, then commit and push.'
