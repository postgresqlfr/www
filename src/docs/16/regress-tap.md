---
title: "33.4. Tests TAP"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="regress.html">Tests de régression</a></span> » <span class="breadcrumb-node">Tests TAP</span><div class="supported-versions">Supported Versions: <a href="../18/regress-tap.html">18</a> / <a href="../17/regress-tap.html">17</a> / <strong>16</strong> / <a href="../15/regress-tap.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="regress-variant.html" title="33.3. Fichiers de comparaison de variants">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="regress.html" title="Chapitre 33. Tests de régression">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="regress-coverage.html" title="33.5. Examen de la couverture des tests">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">33.3. Fichiers de comparaison de variants </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 33.5. Examen de la couverture des tests</td></tr></table></div></div>

## 33\.4\. Tests TAP { id="REGRESS-TAP" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="regress-tap.html#REGRESS-TAP-VARS">33.4.1. Variables d'environnement</a></span></dt></dl></div><p>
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

### 33\.4\.1\. Variables d'environnement { id="REGRESS-TAP-VARS" }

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
      </p></div>
