---
title: "SET ROLE"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">SET ROLE</span><div class="supported-versions">Supported Versions: <a href="../18/sql-set-role.html">18</a> / <a href="../17/sql-set-role.html">17</a> / <a href="../16/sql-set-role.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-set-constraints.html" title="SET CONSTRAINTS">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-set-session-authorization.html" title="SET SESSION AUTHORIZATION">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">SET CONSTRAINTS </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> SET SESSION AUTHORIZATION</td></tr></table></div><a id="SQL-SET-ROLE"></a><div class="titlepage"></div><a id="id-1.9.3.176.1" class="indexterm"></a></div>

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
   session SQL en cours à <em class="replaceable"><code>nom_rôle</code></em>. Le nom du rôle peut être
   un identifiant ou une chaîne littérale.
   Après <code class="command">SET ROLE</code>, la vérification des droits sur les commandes SQL
   est identique à ce qu'elle serait si le rôle nommé s'était lui-même connecté.
  </p><p>
   Il est obligatoire que l'utilisateur de la session courante soit membre
   du rôle <em class="replaceable"><code>nom_rôle</code></em>
   (si l'utilisateur de la session est superutilisateur, tous les rôles sont
   utilisables).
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
   privilèges d'un utilisateur. Si le rôle de l'utilisateur de la
   session comprend l'attribut <code class="literal">INHERIT</code>, alors il
   acquiert automatiquement les droits de chaque rôle qu'il peut prendre
   par la commande <code class="command">SET ROLE</code> ; dans
   ce cas, <code class="command">SET ROLE</code> supprime tous les droits affectés
   directement à l'utilisateur de la session et les autres droits des rôles
   dont il est membre, ne lui laissant que les droits disponibles sur le rôle
   nommé. A l'opposé, si le rôle session de l'utilisateur dispose de
   l'attribut <code class="literal">NOINHERIT</code>, <code class="command">SET ROLE</code> supprime les droits
   affectés directement à l'utilisateur session et les remplace par les
   privilèges du rôle nommé.
  </p><p>
   En particulier, quand un utilisateur choisit un rôle autre que
   superutilisateur via <code class="command">SET ROLE</code>, il perd les droits
   superutilisateur.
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
