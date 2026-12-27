---
title: "SET SESSION AUTHORIZATION"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">SET SESSION AUTHORIZATION</span><div class="supported-versions">Supported Versions: <a href="../18/sql-set-session-authorization.html">18</a> / <a href="../17/sql-set-session-authorization.html">17</a> / <strong>16</strong> / <a href="../15/sql-set-session-authorization.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-set-role.html" title="SET ROLE">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-set-transaction.html" title="SET TRANSACTION">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">SET ROLE </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> SET TRANSACTION</td></tr></table></div><a id="SQL-SET-SESSION-AUTHORIZATION"></a><div class="titlepage"></div><a id="id-1.9.3.177.1" class="indexterm"></a></div>

## <span class="refentrytitle">SET SESSION AUTHORIZATION</span>

<div class="pgContent"><p>SET SESSION AUTHORIZATION — Initialise l'identifiant de session de l'utilisateur et
   l'identifiant de l'utilisateur actuel de la session en cours</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">SET [ SESSION | LOCAL ] SESSION AUTHORIZATION <em class="replaceable"><code>nom_utilisateur</code></em>
SET [ SESSION | LOCAL ] SESSION AUTHORIZATION DEFAULT
RESET SESSION AUTHORIZATION
  </pre></div>

## Description { id="id-1.9.3.177.5" }

<div class="pgContent"><p>
   Cette commande positionne l'identifiant de session de l'utilisateur et
   celui de l'utilisateur courant pour la session SQL en cours à <em class="replaceable"><code>nom_utilisateur</code></em>.
   Le nom de l'utilisateur peut être un identifiant ou une chaîne
   littérale. En utilisant cette commande, il est possible, par exemple, de
   devenir temporairement un utilisateur non privilégié et de redevenir plus
   tard superutilisateur.
  </p><p>
   L'identifiant de session de l'utilisateur est initialement positionné
   au nom de l'utilisateur (éventuellement authentifié) fourni par le client.
   L'identifiant de l'utilisateur courant est habituellement
   identique à l'identifiant de session de l'utilisateur mais il peut être
   temporairement modifié par le contexte de fonctions
   <code class="literal">SECURITY DEFINER</code>
   ou de mécanismes similaires ; il peut aussi être changé par
   <a class="link" href="sql-set-role.html" title="SET ROLE"><code class="command">SET ROLE</code></a>. L'identifiant de
   l'utilisateur courant est essentiel à la vérification des permissions.
  </p><p>
   L'identifiant de session de l'utilisateur ne peut être changé que si
   l'utilisateur de session initial (l'<em class="firstterm">utilisateur authentifié</em>)
   dispose des privilèges superutilisateur. Dans le cas contraire, la commande
   n'est acceptée que si elle fournit le nom de l'utilisateur authentifié.
  </p><p>
   Les modificateurs <code class="literal">SESSION</code> et <code class="literal">LOCAL</code> agissent de la même
   façon que la commande standard <a class="link" href="sql-set.html" title="SET"><code class="command">SET</code></a>.
  </p><p>
   Les formes <code class="literal">DEFAULT</code> et <code class="literal">RESET</code> réinitialisent les
   identifiants courant et de session de l'utilisateur
   à ceux de l'utilisateur originellement authentifié.
   Tout utilisateur peut les exécuter.
  </p></div>

## Notes { id="id-1.9.3.177.6" }

<div class="pgContent"><p>
   <code class="command">SET SESSION AUTHORIZATION</code> ne peut pas être utilisé dans
   une fonction <code class="literal">SECURITY DEFINER</code>.
  </p></div>

## Exemples { id="id-1.9.3.177.7" }

<div class="pgContent"><pre class="programlisting">SELECT SESSION_USER, CURRENT_USER;

 session_user | current_user
--------------+--------------
 peter        | peter

SET SESSION AUTHORIZATION 'paul';

SELECT SESSION_USER, CURRENT_USER;

 session_user | current_user
--------------+--------------
 paul         | paul
  </pre></div>

## Compatibilité { id="id-1.9.3.177.8" }

<div class="pgContent"><p>
   Le standard SQL autorise l'apparition de quelques autres expressions à la
   place de <em class="replaceable"><code>nom_utilisateur</code></em>. Dans la pratique, ces
   expressions ne sont pas importantes. <span class="productname">PostgreSQL</span>
   autorise la syntaxe de l'identifiant
   (<code class="literal">"<em class="replaceable"><code>nom_utilisateur</code></em>"</code>) alors que
   SQL ne le permet pas. SQL n'autorise pas l'exécution de cette commande au
   cours d'une transaction ; <span class="productname">PostgreSQL</span>
   n'impose pas cette restriction parce qu'il n'y a pas lieu de le faire. Les
   modificateurs <code class="literal">SESSION</code> et <code class="literal">LOCAL</code> sont
   des extensions <span class="productname">PostgreSQL</span> tout comme la syntaxe
   <code class="literal">RESET</code>.
  </p><p>
   Le standard laisse la définition des droits nécessaires à l'exécution de
   cette commande à l'implantation.
  </p></div>

## Voir aussi { id="id-1.9.3.177.9" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-set-role.html" title="SET ROLE"><span class="refentrytitle">SET ROLE</span></a></span></div>
