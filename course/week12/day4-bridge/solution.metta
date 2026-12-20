(= (check $a $b) (if (== $a $b) pass (mismatch $a $b)))

!(check (qml-bell-00 "bell") 0.5)
!(check (> (qml-bell-00 "bell") 0.4) True)
