## Wrong player
If the detector tracks the wicketkeeper instead of the batter, inspect bounding boxes near the crease across consecutive frames. Compare each candidate with the selected batting region and check whether the tracked identity switches during the shot.

## Missing elbow
When MediaPipe loses the elbow or wrist landmark, review the frame for occlusion or cropping. Try a side-view clip with the full body visible. Exclude frames with low landmark visibility from joint angle calculations.
