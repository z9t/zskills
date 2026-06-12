on run argv
	set wIdx to 0
	set tIdx to 0
	set targetURL to ""
	set browser to "Safari"

	if (count of argv) < 2 then
		return "{\"items\":[{\"title\":\"Usage: focus-tab <windowIndex> <tabIndex> [url] [browser]\"}]}"
	end if

	try
		set wIdx to (item 1 of argv) as integer
		set tIdx to (item 2 of argv) as integer
	end try

	if (count of argv) is greater than or equal to 3 then set targetURL to item 3 of argv
	if (count of argv) is greater than or equal to 4 then set browser to item 4 of argv

	if browser is "chrome" then set browser to "Google Chrome"
	if browser is "edge" then set browser to "Microsoft Edge"
	if browser is "brave" then set browser to "Brave Browser"
	if browser is "vivaldi" then set browser to "Vivaldi"
	if browser is "arc" then set browser to "Arc"
	if browser is "orion" then set browser to "Orion"

	tell application browser
		if not running then
			launch
			return "{\"items\":[{\"title\":\"Launching " & browser & "...\",\"subtitle\":\"Try again once launched\"}]}"
		end if

		activate

		set wCount to count of windows
		if wIdx < 1 or wIdx > wCount then
			return "{\"items\":[{\"title\":\"Window " & wIdx & " not found\",\"subtitle\":\"" & browser & " has " & wCount & " window(s)\"}]}"
		end if

		set win to window wIdx
		set tabCount to count of tabs of win
		if tIdx < 1 or tIdx > tabCount then
			return "{\"items\":[{\"title\":\"Tab " & tIdx & " not found\",\"subtitle\":\"Window " & wIdx & " has " & tabCount & " tabs\"}]}"
		end if

		set targetTab to tab tIdx of win
		set current tab of win to targetTab
		set visible of win to false
		set visible of win to true

		set tabTitle to title of targetTab
		set tabURL to URL of targetTab

		return "{\"items\":[{\"title\":\"Switched to: " & tabTitle & "\",\"subtitle\":\"" & tabURL & "\",\"windowIndex\":" & (wIdx - 1) & ",\"tabIndex\":" & (tIdx - 1) & "}]}"
	end tell
end run
