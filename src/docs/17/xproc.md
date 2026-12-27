---
title: "36.4. Procédures utilisateur"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="extend.html">Étendre <acronym class="acronym">SQL</acronym></a></span> » <span class="breadcrumb-node">Procédures utilisateur</span><div class="supported-versions">Supported Versions: <a href="../18/xproc.html">18</a> / <strong>17</strong> / <a href="../16/xproc.html">16</a> / <a href="../15/xproc.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="xfunc.html" title="36.3. Fonctions utilisateur">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="extend.html" title="Chapitre 36. Étendre SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="xfunc-sql.html" title="36.5. Fonctions en langage de requêtes (SQL)">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">36.3. Fonctions utilisateur </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> 36.5. Fonctions en langage de requêtes (<acronym class="acronym">SQL</acronym>)</td></tr></table></div></div>

## 36\.4\. Procédures utilisateur { id="XPROC" }

<div class="pgContent"><a id="id-1.8.3.7.2" class="indexterm"></a><p>
  Les différences clés sont :

  </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
     Les procédures sont définies avec la commande <a class="link" href="sql-createprocedure.html" title="CREATE PROCEDURE"><code class="command">CREATE
     PROCEDURE</code></a>, et non pas <code class="command">CREATE
     FUNCTION</code>.
    </p></li><li class="listitem"><p>
     Les procédures ne renvoient pas une valeur ; de ce fait,
     <code class="command">CREATE PROCEDURE</code> n'a pas de clause
     <code class="literal">RETURNS</code>. Néanmoins, des procédures peuvent renvoyer à
     la place des données à leurs appelants via des paramètres en sortie.
    </p></li><li class="listitem"><p>
     Alors qu'une fonction est appelée au sein d'une requête ou d'une commande
     DML, une procédure est appelée en isolation en utilisant la commande
     <a class="link" href="sql-call.html" title="CALL"><code class="command">CALL</code></a>.
    </p></li><li class="listitem"><p>
     Une procédure peut valider ou annuler des transactions lors de son
     exécution (puis commencer automatiquement une nouvelle transaction), à
     partir du moment où la commande <code class="command">CALL</code> qui l'a appelé ne
     fait pas partie d'un bloc de transaction explicite. Une fonction ne peut
     pas faire ça.
    </p></li><li class="listitem"><p>
     Certains attributs de fonction, tels que la volatilité, ne s'appliquent pas
     aux procédures. Ces attributs contrôlent l'utilisation de la fonction dans
     une requête, et ne sont pas pertinents dans le cas de procédures.
    </p></li></ul></div><p>
  </p><p>
  Les explications présentes dans les sections suivantes concernant comment
  définir des fonctions utilisateurs s'appliquent également aux procédures, à
  la différence des points ci-dessus.
 </p><p>
  Collectivement, les fonctions et les procédures sont également appelées des
  <em class="firstterm">routines</em><a id="id-1.8.3.7.5.2" class="indexterm"></a>.
  Il y a des commandes telles que <a class="link" href="sql-alterroutine.html" title="ALTER ROUTINE"><code class="command">ALTER
  ROUTINE</code></a> et <a class="link" href="sql-droproutine.html" title="DROP ROUTINE"><code class="command">DROP
  ROUTINE</code></a> qui peuvent s'appliquer sur des fonctions
  ou des procédures sans avoir besoin de savoir de quel type il s'agit.
  Veuillez noter, toutefois, qu'il n'y a pas de commande
  <code class="literal">CREATE ROUTINE</code>.
 </p></div>
