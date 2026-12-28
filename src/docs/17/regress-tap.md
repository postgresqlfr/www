---
title: "31.4. Tests TAP"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="regress.html">Tests de régression</a></span> » <span class="breadcrumb-node">Tests TAP</span><div class="supported-versions">Supported Versions: <a href="../18/regress-tap.html">18</a> / <strong>17</strong> / <a href="../16/regress-tap.html">16</a> / <a href="../15/regress-tap.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="regress-variant.html" title="31.3. Fichiers de comparaison de variants"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 31.3. Fichiers de comparaison de variants</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="regress.html" title="Chapitre 31. Tests de régression"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/regress-tap.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="regress-coverage.html" title="31.5. Examen de la couverture des tests">31.5. Examen de la couverture des tests <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 31\.4\. Tests TAP { id="REGRESS-TAP" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="regress-tap.html#REGRESS-TAP-VARS">31.4.1. Variables d'environnement</a></span></dt></dl></div><p>
    Différents tests, en particulier les tests des programmes clients sous
    <code class="filename">src/bin</code>, utilisent les outils TAP de Perl et sont
    exécutés en utilisant le programme de tests Perl appelé
    <code class="command">prove</code>.
    Les programmes de test clients situés dans <code class="filename">src/bin</code>
    utilisent les outils Perl TAP et sont exécutés par <code class="command">prove</code>.
    Il est possible de passer des options en ligne de commande à
    <code class="command">prove</code> en positionnant la variable <code class="command">make</code>
    <code class="varname">PROVE_FLAGS</code>, par exemple :
</p><pre class="programlisting">
make -C src/bin check PROVE_FLAGS='--timer'
      </pre><p>
      Voir la page de manuel de <code class="command">prove</code> pour plus
      d'information.
     </p><p>
      La variable <code class="varname">PROVE_TESTS</code> de la commande
      <code class="command">make</code> peut être utilisée pour définir une liste de
      chemins relatifs séparés par des espaces blancs, vers le
      <code class="filename">Makefile</code> appelant <code class="command">prove</code> pour
      lancer le sous-ensemble spécifié de tests à la place de la valeur par
      défaut <code class="filename">t/*.pl</code>. Par exemple :
      </p><pre class="programlisting">
make check PROVE_TESTS='t/001_test1.pl t/003_test3.pl'
      </pre><p>
     </p><p>
      Les tests TAP nécessitent le module <code class="literal">IPC::Run</code>.
      Ce module est disponible depuis <a class="ulink" href="https://metacpan.org/dist/IPC-Run" target="_top">CPAN</a> ou un paquet du système d'exploitation.
      Ils requièrent aussi que <span class="productname">PostgreSQL</span> soit
      configuré avec l'option <code class="option">--enable-tap-tests</code>.
     </p><p>
      En général, les tests TAP testeront les exécutables dans une
      arborescence d'installation préalable si vous exécutez <code class="literal">make
       installcheck</code>, ou construirons une nouvelle arborescence d'installation
      locale à partir des sources courants si vous dites <code class="literal">make check</code>.
      Dans tous les cas, ils initialiseront une instance locale (répertoire de données)
      et exécuteront temporairement un serveur dessus. Certains de ces tests
      s'exécutent avec plus d'un serveur. De ce fait, ces tests peuvent être très
      consommateurs en ressource.
     </p><p>
      Il est important de réaliser que les tests TAP démarreront les serveurs
      de test même quand vous utilisez <code class="literal">make
       installcheck</code> ; ceci est contraire à l'infrastructure
      traditionnelle de tests (donc non TAP) qui s'attend à utiliser un
      serveur de tests déjà en cours d'exécution. Certains sous-répertoires de
      PostgreSQL contiennent à la fois des tests dans le style traditionnel et
      d'autres dans le style TAP, ceci signifiant que <code class="literal">make
       installcheck</code> produira un mix de résultats provenant de
      serveurs temporaires et d'un serveur de tests déjà en cours d'exécution.
     </p></div>

### 31\.4\.1\. Variables d'environnement { id="REGRESS-TAP-VARS" }

<div class="pgContent"><p>
       Les répertoires de données sont nommés en accord avec le nom du fichier
       de test. Si la variable d'environnement
       <code class="varname">PG_TEST_NOCLEAN</code> est configuré, les répertoires de
       données seront conservés quelque soit le statut du test. Par exemple,
       pour conserver le répertoire de données quelque soit les résultats du
       test lors de l'exécution des tests de
       <span class="application">pg_dump</span> :
   </p><pre class="programlisting">
   PG_TEST_NOCLEAN=1 make -C src/bin/pg_dump check
   </pre><p>
       Cette variable d'environnement empêche aussi la suppression des
       répertoires temporaires de tests.
      </p><p>
       Beaucoup d'operations des suites de tests utilise une limite de temps à
       180 secondes, ce qui pourrait amener des arrêts sur les serveurs lents.
       Configurer la variable d'environnement
       <code class="varname">PG_TEST_TIMEOUT_DEFAULT</code> à une valeur plus haute
       évitera cela.
      </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="regress-variant.html" title="31.3. Fichiers de comparaison de variants"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 31.3. Fichiers de comparaison de variants</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="regress.html" title="Chapitre 31. Tests de régression"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/regress-tap.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="regress-coverage.html" title="31.5. Examen de la couverture des tests">31.5. Examen de la couverture des tests <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/regress-tap.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/regress.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
