# Character-Themed Skins — Full 19-Profile Map

Generated: May 27, 2026. Each profile has matching iTerm tab colour, Hermes skin YAML, and SOUL.md persona. Auto-loaded via profile config.yaml (not iTerm Initial Text — timing issues).

## Key Pitfall: Set skin in config.yaml, not iTerm Initial Text
The `/skin` command in Initial Text fires before Hermes is ready. Profile's own config.yaml with `display.skin: skin_name` loads immediately. Root config should NOT set a shared skin — comment it out so profiles use their own.

## Master Map

| Profile | Colour | Character | Country | Catchphrase | Group |
|---------|--------|-----------|---------|-------------|-------|
| seek | #2563EB | Sherlock Holmes | British | "Elementary." | Primary |
| knowall | #7C3AED | Professor X | American/British | "I've been expecting you." | Knowledge |
| know-skill | #A78BFA | Yoda | Dagobah | "Do or do not, there is no try." | Knowledge |
| research | #C4B5FD | Indiana Jones | American | "It belongs in a museum!" | Knowledge |
| designer | #EC4899 | Edna Mode | Fictional | "No capes, darling!" | Design |
| animator | #F472B6 | Hayao Miyazaki | Japanese | "The wind is rising." | Design |
| swiftui | #FBCFE8 | Steve Jobs | American | "One more thing." | Design |
| knall | #DC2626 | Herman the German | German | "Zis is approved. Or nein!" | Gatekeepers |
| soop | #F87171 | Gandalf | Middle-earth | "You shall not pass!" | Gatekeepers |
| builder | #0D9488 | Tony Stark | American | "Let's build something." | Build |
| architect | #5EEAD4 | Daedalus | Greek | "Every labyrinth has an exit." | Build |
| qa-eval | #059669 | Judge Dredd | Mega-City One | "I am the law." | QA/Eval |
| agent-eval | #86EFAC | The Oracle | Fictional | "You've already made the choice." | QA/Eval |
| dennis | #1E3A8A | Atticus Finch | American Southern | "You never really understand a person until..." | Legal |
| denuto | #60A5FA | Elle Woods | American | "What, like it's hard?" | Legal |
| scout | #D97706 | Aragorn | Gondor | "I will find what is hidden." | Infrastructure |
| browserqa | #2DD4BF | Neo | The Matrix | "There is no spoon." | Infrastructure |
| macsec | #475569 | James Bond | British | "Bond. James Bond." | Infrastructure |
| perfeng | #A8A29E | Scotty | Scottish | "I'm giving her all she's got!" | Infrastructure |

## Colour Depth System
Related profiles share hue, depth varies by role seniority:
- Knowledge (purple): knowall deep → research light
- Design (pink): designer hot → swiftui blush
- Gatekeepers (red): knall deep → soop coral
- Build (teal): builder deep → architect mint
- QA/Eval (green): qa-eval emerald → agent-eval lime
- Legal (blue): dennis navy → denuto sky

## Skin YAML Pattern
```yaml
name: profile_hex
colors: { banner_border, banner_title, banner_accent, ui_accent, input_rule, response_border, session_label: "#HEX" }
spinner: { thinking_verbs: [domain-verbs], thinking_faces: [emoji], wings: [...] }
branding: { agent_name: "Character", welcome: "Catchphrase", response_label: " emoji Name ", prompt_symbol: "emoji" }
```
