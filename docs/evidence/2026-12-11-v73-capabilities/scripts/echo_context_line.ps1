# Echo cases for hooks/context-line.ps1 (hooks/README "Echo cases"), run in a hidden console on real stdin.
# usage: powershell -NoProfile -File echo_context_line.ps1 -Hook <context-line.ps1> -Over <a session log whose last
#        usage is past the line> -Under <a session log under the line> -Work <an empty scratch directory>
# Paths must not contain spaces; give the two logs with forward slashes (they are embedded in JSON).
param([Parameter(Mandatory)][string]$Hook, [Parameter(Mandatory)][string]$Over,
      [Parameter(Mandatory)][string]$Under, [Parameter(Mandatory)][string]$Work)
$ErrorActionPreference = 'Stop'
New-Item -ItemType Directory -Force $Work | Out-Null
$commitOver = '{"tool_input":{"command":"cd x && git commit -m y"},"transcript_path":"' + $Over + '"}'
$commitUnder = '{"tool_input":{"command":"cd x && git commit -m y"},"transcript_path":"' + $Under + '"}'
$cases = @(
  @{ n = '1 commit, over the line'; j = $commitOver; a = '' },
  @{ n = '2 commit, under the line'; j = $commitUnder; a = '' },
  @{ n = '3 under the line, -Line 1000'; j = $commitUnder; a = ' -Line 1000' },
  @{ n = '4 git status'; j = '{"tool_input":{"command":"git status"},"transcript_path":"' + $Over + '"}'; a = '' },
  @{ n = '5 git log piped to grep commit'; j = '{"tool_input":{"command":"git log --oneline | grep commit"},"transcript_path":"' + $Over + '"}'; a = '' },
  @{ n = '6 commit inside a subagent'; j = '{"agent_id":"a1","tool_input":{"command":"git commit -m y"},"transcript_path":"' + $Over + '"}'; a = '' },
  @{ n = '7 transcript file missing'; j = '{"tool_input":{"command":"git commit -m y"},"transcript_path":"C:/nope/none.jsonl"}'; a = '' },
  @{ n = '8 no transcript_path'; j = '{"tool_input":{"command":"git commit -m y"}}'; a = '' },
  @{ n = '9 bad JSON'; j = '{not json'; a = '' },
  @{ n = '10 message arrives, over the line'; j = '{"hook_event_name":"UserPromptSubmit","prompt":"x","transcript_path":"' + $Over + '"}'; a = '' },
  @{ n = '11 message arrives, under the line'; j = '{"hook_event_name":"UserPromptSubmit","prompt":"x","transcript_path":"' + $Under + '"}'; a = '' },
  @{ n = '12 message arrives inside a subagent'; j = '{"hook_event_name":"UserPromptSubmit","agent_id":"a1","prompt":"x","transcript_path":"' + $Over + '"}'; a = '' },
  @{ n = '13 commit, over the line, event named'; j = '{"hook_event_name":"PostToolUse","tool_input":{"command":"git commit -m y"},"transcript_path":"' + $Over + '"}'; a = '' }
)
$in = Join-Path $Work 'in.json'; $out = Join-Path $Work 'out.txt'
foreach ($c in $cases) {
  [IO.File]::WriteAllBytes($in, [Text.Encoding]::UTF8.GetBytes($c.j))
  [IO.File]::WriteAllText($out, '')
  $arg = "chcp 936 >nul & powershell -NoProfile -File $Hook$($c.a) < $in > $out 2>&1"
  $p = Start-Process -FilePath cmd -ArgumentList '/c', $arg -WindowStyle Hidden -Wait -PassThru
  $txt = [IO.File]::ReadAllText($out)
  $k = [regex]::Match($txt, 'about (\d+)k').Groups[1].Value
  $new = $txt.Contains('Enable nothing in this session')
  $jsonOk = $false
  if ($txt.Trim()) { try { $null = $txt | ConvertFrom-Json; $jsonOk = $true } catch {} }
  $ev = ''
  if ($jsonOk) { $ev = ($txt | ConvertFrom-Json).hookSpecificOutput.hookEventName }
  "{0} | exit={1} | chars={2} | k={3} | event={4} | capability_sentence={5} | message_variant={6}" -f $c.n, $p.ExitCode, $txt.Trim().Length, $k, $ev, $new, $txt.Contains('A message has just arrived')
}
$bytes = [IO.File]::ReadAllBytes($Hook)
"non-ASCII bytes in hook: " + @($bytes | Where-Object { $_ -gt 127 }).Count
