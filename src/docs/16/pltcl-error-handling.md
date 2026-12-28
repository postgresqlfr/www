---
title: "44.8. Gestion des erreurs avec PL/Tcl"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="pltcl.html">PL/Tcl  --  Langage de procédures Tcl</a></span> » <span class="breadcrumb-node">Gestion des erreurs avec PL/Tcl</span><div class="supported-versions">Supported Versions: <a href="../18/pltcl-error-handling.html">18</a> / <a href="../17/pltcl-error-handling.html">17</a> / <strong>16</strong> / <a href="../15/pltcl-error-handling.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="pltcl-event-trigger.html" title="44.7. Fonctions trigger sur événement en PL/Tcl"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 44.7. Fonctions trigger sur événement en PL/Tcl</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="pltcl.html" title="Chapitre 44. PL/Tcl  --  Langage de procédures Tcl"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/pltcl-error-handling.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="pltcl-subtransactions.html" title="44.9. Sous-transactions explicites dans PL/Tcl">44.9. Sous-transactions explicites dans PL/Tcl <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 44\.8\. Gestion des erreurs avec PL/Tcl { id="PLTCL-ERROR-HANDLING" }

<div class="pgContent"><a id="id-1.8.9.12.2" class="indexterm"></a><p>
   Le code Tcl contenu ou appelé à partir d'une fonction PL/Tcl peut lever
   une erreur, soit en exécutant des opérations invalides ou en générant
   une erreur en utilisant la commande Tcl <code class="function">error</code> ou la
   commande PL/Tcl <code class="function">elog</code>. Si une erreur n'est pas
   rattrapée mais est autorisée à être propagée en dehors du niveau racine de
   l'exécution de la fonction PL/Tcl, elle est rapportée comme une erreur SQL
   dans la requête appelant la fonction.
  </p><p>
   Les erreurs SQL survenant dans les commandes PL/Tcl
   <code class="function">spi_exec</code>, <code class="function">spi_prepare</code>
   et <code class="function">spi_execp</code> sont rapportées comme des erreurs Tcl,
   donc elles sont récupérables par la commande Tcl <code class="function">catch</code>.
   (Chacune des ces commandes PL/Tcl exécutent leurs opérations SQL dans une
   sous transaction, qui est annulée en cas d'erreur, si bien que n'importe
   quelle opération partiellement terminée sera automatiquement nettoyée.)
   De la même façon, si une erreur se propage en dehors du niveau racine sans
   avoir été rattrapée, elle sera rapportée en erreur SQL.
  </p><p>
   Tcl fournit une variable <code class="varname">errorCode</code> pouvant représenter
   des informations supplémentaires sur une erreur dans un format qui est
   simple à interpréter pour les programmes Tcl. Le contenu est dans le format
   liste Tcl, et le premier mot identifie le sous-système ou la bibliothèque
   rapportant l'erreur ; au-delà, le contenu est laissé au sous-système
   individuel ou à la bibliothèque. Pour les erreurs au niveau base rapportées
   par les commandes PL/Tcl commands, le premier mot est
   <code class="literal">POSTGRES</code>, le second est le numéro de version du serveur,
   et les mots supplémentaires sont les paires nom/valeur des champs fournissant
   des informations détaillées sur l'erreur.
   Les champs <code class="varname">SQLSTATE</code>, <code class="varname">condition</code>
   et <code class="varname">message</code> sont toujours fournies (les deux premiers
   représentent le code d'erreur et le nom de la condition comme indiqués dans
   <a class="xref" href="errcodes-appendix.html" title="Annexe A. Codes d'erreur de PostgreSQL">Annexe A</a>). Les champs potentiellement présents
   incluent
   <code class="varname">detail</code>, <code class="varname">hint</code>, <code class="varname">context</code>,
   <code class="varname">schema</code>, <code class="varname">table</code>, <code class="varname">column</code>,
   <code class="varname">datatype</code>, <code class="varname">constraint</code>,
   <code class="varname">statement</code>, <code class="varname">cursor_position</code>,
   <code class="varname">filename</code>, <code class="varname">lineno</code> et
   <code class="varname">funcname</code>.
  </p><p>
   Une façon agréable de travailler avec l'information
   <code class="varname">errorCode</code> de PL/Tcl est de la charger dans un tableau
   pour que les noms du champ deviennent des indices du tableau. Un code
   relatif ressemblerait à ceci :
   </p><pre class="programlisting">
if {[catch { spi_exec $sql_command }]} {
    if {[lindex $::errorCode 0] == "POSTGRES"} {
        array set errorArray $::errorCode
        if {$errorArray(condition) == "undefined_table"} {
            # gestion de la table manquante
        } else {
            # gestion des autres types d'erreur SQL
        }
    }
}
   </pre><p>
   (Les symboles deux-points spécifient explicitement que
   <code class="varname">errorCode</code> est une variable globale.)
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="pltcl-event-trigger.html" title="44.7. Fonctions trigger sur événement en PL/Tcl"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 44.7. Fonctions trigger sur événement en PL/Tcl</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="pltcl.html" title="Chapitre 44. PL/Tcl  --  Langage de procédures Tcl"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/pltcl-error-handling.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="pltcl-subtransactions.html" title="44.9. Sous-transactions explicites dans PL/Tcl">44.9. Sous-transactions explicites dans PL/Tcl <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/pltcl-error-handling.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/pltcl.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
