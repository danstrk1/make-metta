
; OpenPsi Core Rules
(= (psi-select $drive)
   (let $s (match &self (PsiDrive $drive $s) $s)
        (if (py-gt $s 0.5)
            (match &self (PsiAction $a (satisfies $drive)) $a)
            no-action)))

(= (psi-act $action)
   (let $drive (match &self (PsiAction $action (satisfies $d)) $d)
        (let $s (match &self (PsiDrive $drive $s) $s)
             (let $new-s (py-sub $s 0.5)
                  (let $_ (remove-atom &self (PsiDrive $drive $s))
                       (let $_ (add-atom &self (PsiDrive $drive $new-s))
                            $new-s))))))

(PsiAction PracticeRecursion (satisfies Recursion))
!(match &self (PsiAction $a (satisfies Recursion)) $a)
