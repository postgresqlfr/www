---
title: "44.11. Configuration PL/Tcl"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="pltcl.html">PL/Tcl  --  Langage de procédures Tcl</a></span> » <span class="breadcrumb-node">Configuration PL/Tcl</span><div class="supported-versions">Supported Versions: <a href="../18/pltcl-config.html">18</a> / <a href="../17/pltcl-config.html">17</a> / <strong>16</strong> / <a href="../15/pltcl-config.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="pltcl-transactions.html" title="44.10. Gestion des transactions"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 44.10. Gestion des transactions</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="pltcl.html" title="Chapitre 44. PL/Tcl  --  Langage de procédures Tcl"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/pltcl-config.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="pltcl-procnames.html" title="44.12. Noms de procédure Tcl">44.12. Noms de procédure Tcl <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 44\.11\. Configuration PL/Tcl { id="PLTCL-CONFIG" }

<div class="pgContent"><p>
   Cette section liste les paramètre de configuration qui affectent
   <span class="application">PL/Tcl</span>.
  </p><div class="variablelist"><dl class="variablelist"><dt id="GUC-PLTCL-START-PROC"><span class="term">
     <code class="varname">pltcl.start_proc</code> (<code class="type">string</code>)
     <a id="id-1.8.9.15.3.1.1.3" class="indexterm"></a>
    </span> <a href="#GUC-PLTCL-START-PROC" class="id_link">#</a></dt><dd><p>
      Ce paramètre, s'il est positionné à autre chose qu'une chaîne vide,
      spécifie le nom (potentiellement qualifié du schéma) d'ue fonction
      PL/Tcl sans paramètre qui doit être exécutée chaque fois qu'un nouvel
      interpréteur Tcl est créé pour Pl/Tcl.  Une telle fonction peut
      effectuer une initialisation pour la session, comme charger du code Tcl
      additionnel.  Un nouvel interpréteur Tcl est créé wuen une fonction
      PL/Tcl est exécutée pour la première fois dans une session, ou quand un
      autre interpréteur doit être créé du fait de l'appel à une fonction
      PL/Tcl par un nouveau rôle SQL.
     </p><p>
      La fonction référencée doit être écrite dans le langage
      <code class="literal">pltcl</code>, et ne doit pas être marquée comme
      <code class="literal">SECURITY DEFINER</code>.  (Ces restrictions s'assurent que
      la fonction est lancée dans l'interpréteur qu'elle est censée
      initialisée.)  L'utilisateur courant doit avoir l'autorisation
      d'appeler cette fonction également.
     </p><p>
      Si la fonction échoue avec une erreur cela annulera l'appel à la
      fonction qui a causée la création du nouvel interpréteur et l'erreur
      sera propagée jusqu'à la requête appelante, annulant de fait la
      transaction ou sous transaction courante.  Toute action déjà effectuée
      au sein de Tcl ne sera pas annulée; toutefois, cette interpréteur ne
      sera jamais réutilisé.  Si le langage est utilisé à nouveau
      l'initialisation sera de nouveau tentée avec une nouvel interpréteur
      Tcl.
     </p><p>
      Seuls les superutilisateurs peuvent modifier ce paramètre.  Bien que ce
      paramètre puisse être changé au sein d'une session, un tel changement
      n'affectera pas les interpréteurs Tcl qui ont déjà été créés.
     </p></dd><dt id="GUC-PLTCLU-START-PROC"><span class="term">
     <code class="varname">pltclu.start_proc</code> (<code class="type">string</code>)
     <a id="id-1.8.9.15.3.2.1.3" class="indexterm"></a>
    </span> <a href="#GUC-PLTCLU-START-PROC" class="id_link">#</a></dt><dd><p>
      Ce paramètre est exactement comme <code class="varname">pltcl.start_proc</code>,
      sauf qu'il s'applique à PL/TclU.  La fonction référencée doit être
      écrite dans le langage <code class="literal">pltclu</code>.
     </p></dd></dl></div><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="pltcl-transactions.html" title="44.10. Gestion des transactions"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 44.10. Gestion des transactions</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="pltcl.html" title="Chapitre 44. PL/Tcl  --  Langage de procédures Tcl"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/pltcl-config.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="pltcl-procnames.html" title="44.12. Noms de procédure Tcl">44.12. Noms de procédure Tcl <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/pltcl-config.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/pltcl.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
