---
title: "33.5. Examen de la couverture des tests"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="regress.html">Tests de régression</a></span> » <span class="breadcrumb-node">Examen de la couverture des tests</span><div class="supported-versions">Supported Versions: <a href="../18/regress-coverage.html">18</a> / <a href="../17/regress-coverage.html">17</a> / <a href="../16/regress-coverage.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="regress-tap.html" title="33.4. Tests TAP">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="regress.html" title="Chapitre 33. Tests de régression">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="client-interfaces.html" title="Partie IV. Interfaces client">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">33.4. Tests TAP </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> Partie IV. Interfaces client</td></tr></table></div></div>

## 33\.5\. Examen de la couverture des tests { id="REGRESS-COVERAGE" }

<div class="pgContent"><p>
      Le code source de PostgreSQL peut être compilé avec des informations
      supplémentaire sur la couverture des tests, pour qu'il devienne possible
      d'examiner les parties du code couvertes par les tests de régression ou
      par toute suite de tests exécutée avec le code. Cette fonctionnalité
      est supportée en compilant avec GCC et nécessite les programmes
      <code class="command">gcov</code> et <code class="command">lcov</code>.
     </p><p>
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
     </p></div>
