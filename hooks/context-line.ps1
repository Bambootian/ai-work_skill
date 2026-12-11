# context-line.ps1 - Tier 2 (PostToolUse, matcher: Bash|PowerShell) - MACHINE level
# The model cannot see how full its own context is. After every `git commit` (the
# natural breakpoint of this workflow) this hook reads the session transcript, takes
# the context size of the most recent main-thread model response (input + cache-read +
# cache-creation tokens) and, once it is past the line, tells the model to find a safe
# point, hand off and stop. Silent below the line and for every other command.
# The line is an absolute token count: 500000 = half of a 1M window. Register with
# `-Line <n>` to change it (for a 200k-window model use 100000).
# v7.3: also registered on UserPromptSubmit (no matcher). There it measures whenever a message arrives - the user's,
# a scheduled tick, a background task reporting back - so a session that is already past the line learns it before
# it takes new work, and a timed watch that never commits is still measured.
# Exit 0 + JSON additionalContext. Bad stdin JSON = exit 1. A transcript that cannot be
# read, or that holds no usage record in its last 2 MB, is silence (exit 0).
param([int]$Line = 500000)
[Console]::InputEncoding = New-Object System.Text.UTF8Encoding $false
[Console]::OutputEncoding = New-Object System.Text.UTF8Encoding $false
try { $json = [Console]::In.ReadToEnd() | ConvertFrom-Json -ErrorAction Stop }
catch { [Console]::Error.WriteLine('context-line: bad stdin JSON'); exit 1 }
if ($json.agent_id) { exit 0 }
$onPrompt = ([string]$json.hook_event_name -eq 'UserPromptSubmit')
if (-not $onPrompt) {
  $cmd = [string]$json.tool_input.command
  if ($cmd -notmatch '\bgit\s+(?:-[cC]\s+(?:"[^"]*"|\S+)\s+)*commit\b') { exit 0 }
}
$path = [string]$json.transcript_path
if (-not $path) { exit 0 }

$tokens = 0
try {
  $share = [System.IO.FileShare]::ReadWrite -bor [System.IO.FileShare]::Delete
  $fs = New-Object System.IO.FileStream($path, [System.IO.FileMode]::Open, [System.IO.FileAccess]::Read, $share)
  try {
    $start = [Math]::Max([long]0, $fs.Length - 2097152)
    [void]$fs.Seek($start, [System.IO.SeekOrigin]::Begin)
    $buf = New-Object byte[] ([int]($fs.Length - $start))
    $got = 0
    while ($got -lt $buf.Length) {
      $n = $fs.Read($buf, $got, $buf.Length - $got)
      if ($n -le 0) { break }
      $got += $n
    }
  } finally { $fs.Close() }
  $lines = [System.Text.Encoding]::UTF8.GetString($buf, 0, $got).Split([char]10)
  $first = 0
  if ($start -gt 0) { $first = 1 }
  for ($i = $lines.Length - 1; $i -ge $first; $i--) {
    $l = $lines[$i]
    if ($l.IndexOf('"type":"assistant"') -lt 0) { continue }
    if ($l.IndexOf('"isSidechain":true') -ge 0) { continue }
    $u = $l.LastIndexOf('"usage":{')
    if ($u -lt 0) { continue }
    $usage = $l.Substring($u)
    $sum = 0
    foreach ($key in @('input_tokens', 'cache_read_input_tokens', 'cache_creation_input_tokens')) {
      $m = [regex]::Match($usage, '"' + $key + '":(\d+)')
      if ($m.Success) { $sum += [long]$m.Groups[1].Value }
    }
    if ($sum -gt 0) { $tokens = $sum; break }
  }
} catch { exit 0 }

if ($tokens -lt $Line) { exit 0 }
$now = [int][Math]::Round($tokens / 1000)
$lim = [int][Math]::Round($Line / 1000)
$msg = "CONTEXT LINE: this session's context is about ${now}k tokens, past the hand-off line of ${lim}k set by the user (2026-12-10; in a change-loop project see section 6 of that skill). You cannot see your own context usage; this reminder is the signal. Do not start anything new. First judge whether this is a safe moment to stop. Safe (work committed, nothing half-done): rewrite the hand-off in full - the in-flight change's hand-off section, or backlog Now when no change is in flight - with what is done, the single next step, and what is NOT settled (written as not settled, with the current leaning); commit it; end this turn and ask the user to continue in a new session. Enable nothing in this session. Only if the next step fully matches a row of the capability table (capabilities.md beside the change-loop skill; its exclusions and its suggest-once rule apply), show that row's ready-to-send prompt in your closing message and keep it in the hand-off under what is not settled, for the user to send in the new session; never put it under the next step. Not safe (a task half-done, a red tree, a background job about to report): carry on only as far as the nearest safe point, then hand off and stop. That stretch exists only to reach a safe stopping point: no new task group, no new change card, no new topic. If the commit you just made was the hand-off itself, stop now."
$event = 'PostToolUse'
if ($onPrompt) {
  $event = 'UserPromptSubmit'
  $msg = "CONTEXT LINE: this session's context is about ${now}k tokens, past the hand-off line of ${lim}k set by the user. You cannot see your own context usage; this reminder is the signal. A message has just arrived (from the user, a scheduled tick, or a background task). If it asks for new work or switches a capability on, and you have not yet told the user in this session: say in one line that this session is past the line and that the request is better sent in a new session, make sure the hand-off is current, and wait for their word. If they were already told and ask again here, do it and keep it short. If it is a scheduled watch tick: write the hand-off, cancel the timer, and ask the user to send the watch prompt again in a new session. Answering a question, recording a decision, or reaching the nearest safe point of work in flight needs no notice."
}
@{ hookSpecificOutput = @{ hookEventName = $event; additionalContext = $msg } } | ConvertTo-Json -Compress
exit 0
