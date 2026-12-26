<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>33.5. Examen de la couverture des tests</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="regress-tap.html" title="33.4. Tests TAP" /><link rel="next" href="client-interfaces.html" title="Partie IV. Interfaces client" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="regress.html">Tests de régression</a></span> » <span class="breadcrumb-node">Examen de la couverture des tests</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="regress-tap.html" title="33.4. Tests TAP">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="regress.html" title="Chapitre 33. Tests de régression">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="client-interfaces.html" title="Partie IV. Interfaces client">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">33.4. Tests TAP </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> Partie IV. Interfaces client</td></tr></table></div><div class="sect1" id="REGRESS-COVERAGE"><div class="titlepage"><div><div><h2 class="title" style="clear: both">33.5. Examen de la couverture des tests <a href="#REGRESS-COVERAGE" class="id_link">#</a></h2></div></div></div><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="regress-coverage.html#REGRESS-COVERAGE-CONFIGURE">33.5.1. Couverture avec Autoconf et Make</a></span></dt><dt><span class="sect2"><a href="regress-coverage.html#REGRESS-COVERAGE-MESON">33.5.2. Couverture avec Meson</a></span></dt></dl></div><p>
      Le code source de PostgreSQL peut être compilé avec des informations
      supplémentaire sur la couverture des tests, pour qu'il devienne possible
      d'examiner les parties du code couvertes par les tests de régression ou
      par toute suite de tests exécutée avec le code. Cette fonctionnalité
      est supportée en compilant avec GCC et nécessite les programmes
      <code class="literal">gcov</code> et <code class="literal">lcov</code>.
     </p><div class="sect2" id="REGRESS-COVERAGE-CONFIGURE"><div class="titlepage"><div><div><h3 class="title">33.5.1. Couverture avec Autoconf et Make <a href="#REGRESS-COVERAGE-CONFIGURE" class="id_link">#</a></h3></div></div></div><p>
       La suite typique de commandes ressemble à ceci :
       </p><pre class="screen">
./configure --enable-coverage ... OTHER OPTIONS ...
make
make check # or other test suite
make coverage-html
       </pre><p>
       Puis pointez votre navigateur HTML vers <code class="filename">coverage/index.html</code>.
      </p><p>
       Si vous n'avez pas <code class="command">lcov</code> ou préférez une sortie texte
       par rapport à un rapport HTML, vous pouvez exécuter
       </p><pre class="screen">
make coverage
       </pre><p>
       au lieu de <code class="literal">make coverage-html</code>, qui produira des
       fichiers de sortie <code class="filename">.gcov</code> pour chaque fichier source
       concerné par le test. (<code class="literal">make coverage</code> et <code class="literal">make
       coverage-html</code> surchargeront les fichiers de l'autre, donc les
       mixer pourrait apporter de la confusion.)
      </p><p>
       Vous pouvez exécuter différents tests avant de faire la rapport de
       couverture ; le nombre d'exécutions va s'accumuler. Si vous voulez
       réinitialiser le nombre d'exécutions entre vos différents tests,
       exécutez :
       </p><pre class="screen">
make coverage-clean
       </pre><p>
      </p><p>
       Vous pouvez exécuter la commande <code class="literal">make coverage-html</code>
       ou <code class="literal">make coverage</code> dans un sous-répertoire si vous
       voulez un rapport de couverture pour seulement une partie du code.
      </p><p>
       Utilisez <code class="literal">make distclean</code> pour tout nettoyer une fois
       terminé.
      </p></div><div class="sect2" id="REGRESS-COVERAGE-MESON"><div class="titlepage"><div><div><h3 class="title">33.5.2. Couverture avec Meson <a href="#REGRESS-COVERAGE-MESON" class="id_link">#</a></h3></div></div></div><p>
       Une procédure typique ressemble à ceci :
</p><pre class="screen">
meson setup -Db_coverage=true ... OTHER OPTIONS ... builddir/
meson compile -C builddir/
meson test -C builddir/
cd builddir/
ninja coverage-html
</pre><p>
       Puis pointez votre navigateur sur
       <code class="filename">./meson-logs/coveragereport/index.html</code>.
      </p><p>
       Vous pouvez exécuter différents tests avant de créer le rapport
       de couverture ; le nombre d'exécution s'accumulera.
      </p></div></div></div></body></html>