---
title: "SET ROLE"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">SET ROLE</span><div class="supported-versions">Supported Versions: <a href="../18/sql-set-role.html">18</a> / <strong>17</strong> / <a href="../16/sql-set-role.html">16</a> / <a href="../15/sql-set-role.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-set-constraints.html" title="SET CONSTRAINTS">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-set-session-authorization.html" title="SET SESSION AUTHORIZATION">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">SET CONSTRAINTS </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> SET SESSION AUTHORIZATION</td></tr></table></div><a id="SQL-SET-ROLE"></a><div class="titlepage"></div><a id="id-1.9.3.176.1" class="indexterm"></a></div>

## <span class="refentrytitle">SET ROLE</span>

<div class="pgContent"><p>SET ROLE — initialise l'identifiant utilisateur courant de la session en cours</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">SET [ SESSION | LOCAL ] ROLE <em class="replaceable"><code>nom_rôle</code></em>
SET [ SESSION | LOCAL ] ROLE NONE
RESET ROLE
  </pre></div>

## Description { id="id-1.9.3.176.5" }

<div class="pgContent"><p>
   Cette commande positionne l'identifiant utilisateur courant suivant la
   session SQL en cours à <em class="replaceable"><code>nom_rôle</code></em>. Le nom du rôle peut être un
   identifiant ou une chaîne littérale. Après <code class="command">SET ROLE</code>, la
   vérification des droits sur les commandes SQL est identique à ce qu'elle
   serait si le rôle nommé s'était lui-même connecté. Notez que <code class="command">SET
   ROLE</code> et <code class="command">SET SESSION AUTHORIZATION</code> sont des
   exceptions ; la vérification des droits pour ces derniers continuent
   d'utiliser respectivement l'utilisateur courant de la session et
   l'utilisateur initial de la session (l'utilisateur
   <em class="firstterm">authentifié</em>).
  </p><p>
   L'utilisateur actuel de la session doit avoir l'option <code class="literal">SET</code>
   pour l'utilisateur <em class="replaceable"><code>nom_rôle</code></em>
   indiqué, soit directement soit indirectement via une chaîne d'appartenance
   ayant l'option <code class="literal">SET</code>.
   (Si l'utilisateur de la session est superutilisateur, tous les rôles sont
   utilisables.)
  </p><p>
   Les modificateurs <code class="literal">SESSION</code> et <code class="literal">LOCAL</code> agissent de la même
   façon que pour la commande <a class="link" href="sql-set.html" title="SET"><code class="command">SET</code></a>.
  </p><p>
   <code class="literal">SET ROLE NONE</code> initialise l'identifiant utilisateur
   courant avec l'identifiant de la session en cours, tel qu'il est renvoyé
   par <code class="function">session_user</code>. <code class="literal">RESET ROLE</code>
   initialise l'identifiant de l'utilisateur courant avec le paramètre à la
   connexion indiqué par les <a class="link" href="libpq-connect.html#LIBPQ-CONNECT-OPTIONS">options en
   ligne de commande</a>, <a class="link" href="sql-alterrole.html" title="ALTER ROLE"><code class="command">ALTER
   ROLE</code></a> ou <a class="link" href="sql-alterdatabase.html" title="ALTER DATABASE"><code class="command">ALTER
   DATABASE</code></a>, si de tels paramètres existent. Sinon,
   <code class="literal">RESET ROLE</code> initialise l'identifiant utilisateur courant
   avec l'identifiant utilisateur courant. Ces formats peuvent être exécutés
   par tout utilisateur.
  </p></div>

## Notes { id="id-1.9.3.176.6" }

<div class="pgContent"><p>
   L'utilisation de cette commande permet d'étendre ou de restreindre les
   privilèges d'un utilisateur. Si le rôle de la session s'est vu donné
   des membres avec <code class="literal">WITH INHERIT TRUE</code>, il a
   automatiquement tous les droits de chacun de ces rôles. Dans ce cas,
   <code class="command">SET ROLE</code> a pour effet de supprimer tous les droits sauf
   ceux que le rôle cible possède direcement ou hérite. D'un autre côté, si
   le rôle de la session s'est vu donné des membres avec <code class="literal">WITH INHERIT
   FALSE</code>, les droits des rôles donnés ne peuvent pas être utilisés
   par défaut. Néanmoins, si le rôle a été donné avec <code class="literal">WITH SET
   TRUE</code>, l'utilisateur de la session peut utiliser <code class="command">SET
   ROLE</code> pour supprimer les droits affecttés directement à
   l'utilisateur de la session et acquérir à la place les droits du rôle
   nommé. Si le rôle a été donné avec <code class="literal">WITH INHERIT
   FALSE, SET FALSE</code>, alors les droits de ce rôle ne peuvent pas
   être utilisés, que ce soit avec ou sans <code class="literal">SET ROLE</code>.
  </p><p>
   <code class="command">SET ROLE</code> a des effets comparables à
   <a class="link" href="sql-set-session-authorization.html" title="SET SESSION AUTHORIZATION"><code class="command">SET SESSION
   AUTHORIZATION</code></a> mais la vérification des
   droits diffère. De plus, <code class="command">SET SESSION AUTHORIZATION</code>
   détermine les rôles autorisés
   dans les commandes <code class="command">SET ROLE</code> ultérieures alors que
   <code class="command">SET ROLE</code> ne modifie pas les rôles accessibles par
   un futur <code class="command">SET ROLE</code>.
  </p><p>
   <code class="command">SET ROLE</code> ne traite pas les variables de session
   indiqué par les paramètres du rôle (et configurés avec <a class="link" href="sql-alterrole.html" title="ALTER ROLE"><code class="command">ALTER ROLE</code></a> ; cela ne
   survient qu'à la connexion.
  </p><p>
   <code class="command">SET ROLE</code> ne peut pas être utilisé dans une
   fonction <code class="literal">SECURITY DEFINER</code>.
  </p></div>

## Exemples { id="id-1.9.3.176.7" }

<div class="pgContent"><pre class="programlisting">SELECT SESSION_USER, CURRENT_USER;

 session_user | current_user
--------------+--------------
 peter        | peter

SET ROLE 'paul';

SELECT SESSION_USER, CURRENT_USER;

 session_user | current_user
--------------+--------------
 peter        | paul
  </pre></div>

## Compatibilité { id="id-1.9.3.176.8" }

<div class="pgContent"><p>
   <span class="productname">PostgreSQL</span> autorise la syntaxe identifiant
   (<code class="literal">"<em class="replaceable"><code>nom_role</code></em>"</code>) alors que le SQL
   standard impose une chaîne littérale pour le nom du rôle.
   SQL n'autorise pas cette commande lors d'une transaction ;
   <span class="productname">PostgreSQL</span> n'est pas aussi restrictif,
   rien ne justifie cette interdiction. Les modificateurs
   <code class="literal">SESSION</code> et <code class="literal">LOCAL</code> sont des extensions
   <span class="productname">PostgreSQL</span> tout comme la syntaxe <code class="literal">RESET</code>.
  </p></div>

## Voir aussi { id="id-1.9.3.176.9" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-set-session-authorization.html" title="SET SESSION AUTHORIZATION"><span class="refentrytitle">SET SESSION AUTHORIZATION</span></a></span></div>
