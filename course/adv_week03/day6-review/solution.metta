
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

(PsiDrive Recursion 0.4)
(PsiAction PracticeRecursion (satisfies Recursion))
!(psi-select Recursion)
(PsiDrive Logic 0.8)
!(match &self (PsiDrive Logic $s) $s)
