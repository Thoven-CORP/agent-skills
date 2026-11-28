-- Run by rex-watch through `rex do`. Logs five kinds of event from one session's panes to a
-- file: turn-ended, blocked, done, error and removed. Options arrive in the environment
-- (REX_WATCH_LOG, REX_WATCH_NOTIFY), set by the wrapper.
local log_path = os.getenv("REX_WATCH_LOG")
local notify = os.getenv("REX_WATCH_NOTIFY") == "1"
if not log_path or log_path == "" then
  rex.stop(2)
  return
end

-- The root record of a pane has the empty id. prev_root is its last state per block.
local prev_root = {}

-- Returns the event to log for one status report, or nil for plain progress.
local function classify(prev_root_state, id, state)
  if state == "blocked" or state == "done" or state == "error" then
    return state
  end
  if id == "" and state == "idle" and prev_root_state == "working" then
    return "turn-ended"
  end
  return nil
end

-- Tabs and newlines would break the one-line record, so they become spaces.
local function field(v)
  if v == nil then return "" end
  return (tostring(v):gsub("%c", " "))
end

local function write_line(event, block, id, state, app, title)
  local f = io.open(log_path, "a")
  if not f then return end
  f:write(table.concat({
    os.time(), event, block, field(id), field(state), field(app), field(title),
  }, "\t"), "\n")
  f:close()
end

local function block_tail(ctx, ev)
  return tostring(ctx.block_id or ev.block_id or ""):sub(-6)
end

rex.on("terminal.program_status_changed", function(ctx, ev)
  local block = block_tail(ctx, ev)
  local id = ev.id or ""
  local r = ev.record or {}
  local state = r.state
  local event = classify(prev_root[block], id, state)
  if id == "" then prev_root[block] = state end
  if not event then return end
  local app = r.app or r.effective_app
  write_line(event, block, id, state, app, r.title)
  if notify and (event == "turn-ended" or event == "blocked") then
    local what = event == "turn-ended" and "finished its turn" or "is blocked"
    rex.exec({
      "osascript",
      "-e", "on run argv",
      "-e", "display notification (item 2 of argv) with title (item 1 of argv)",
      "-e", "end run",
      field(app ~= nil and app or "Rex"), field(r.title or "") .. " " .. what,
    })
  end
end)

rex.on("terminal.program_status_removed", function(ctx, ev)
  local block = block_tail(ctx, ev)
  for _, id in ipairs(ev.ids or {}) do
    if id == "" then
      prev_root[block] = nil
    else
      write_line("removed", block, id, "", "", "")
    end
  end
end)
