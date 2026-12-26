<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>33.4. Tests TAP</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="regress-variant.html" title="33.3. Fichiers de comparaison de variants" /><link rel="next" href="regress-coverage.html" title="33.5. Examen de la couverture des tests" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="regress.html">Tests de régression</a></span> » <span class="breadcrumb-node">Tests TAP</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="regress-variant.html" title="33.3. Fichiers de comparaison de variants">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="regress.html" title="Chapitre 33. Tests de régression">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="regress-coverage.html" title="33.5. Examen de la couverture des tests">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">33.3. Fichiers de comparaison de variants </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 33.5. Examen de la couverture des tests</td></tr></table></div><div class="sect1" id="REGRESS-TAP"><div class="titlepage"><div><div><h2 class="title" style="clear: both">33.4. Tests TAP <a href="#REGRESS-TAP" class="id_link">#</a></h2></div></div></div><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="regress-tap.html#REGRESS-TAP-VARS">33.4.1. Variables d'environnement</a></span></dt></dl></div><p>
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
     </p><div class="sect2" id="REGRESS-TAP-VARS"><div class="titlepage"><div><div><h3 class="title">33.4.1. Variables d'environnement <a href="#REGRESS-TAP-VARS" class="id_link">#</a></h3></div></div></div><p>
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
      </p></div></div></div></body></html>