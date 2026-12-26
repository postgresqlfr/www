<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>SET SESSION AUTHORIZATION</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-set-role.html" title="SET ROLE" /><link rel="next" href="sql-set-transaction.html" title="SET TRANSACTION" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">SET SESSION AUTHORIZATION</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-set-role.html" title="SET ROLE">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-set-transaction.html" title="SET TRANSACTION">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">SET ROLE </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> SET TRANSACTION</td></tr></table></div><div class="refentry" id="SQL-SET-SESSION-AUTHORIZATION"><div class="titlepage"></div><a id="id-1.9.3.177.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">SET SESSION AUTHORIZATION</span></h2><p>SET SESSION AUTHORIZATION — Initialise l'identifiant de session de l'utilisateur et
   l'identifiant de l'utilisateur actuel de la session en cours</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">SET [ SESSION | LOCAL ] SESSION AUTHORIZATION <em class="replaceable"><code>nom_utilisateur</code></em>
SET [ SESSION | LOCAL ] SESSION AUTHORIZATION DEFAULT
RESET SESSION AUTHORIZATION
  </pre></div><div class="refsect1" id="id-1.9.3.177.5"><h2>Description</h2><p>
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
  </p></div><div class="refsect1" id="id-1.9.3.177.6"><h2>Notes</h2><p>
   <code class="command">SET SESSION AUTHORIZATION</code> ne peut pas être utilisé dans
   une fonction <code class="literal">SECURITY DEFINER</code>.
  </p></div><div class="refsect1" id="id-1.9.3.177.7"><h2>Exemples</h2><pre class="programlisting">SELECT SESSION_USER, CURRENT_USER;

 session_user | current_user
--------------+--------------
 peter        | peter

SET SESSION AUTHORIZATION 'paul';

SELECT SESSION_USER, CURRENT_USER;

 session_user | current_user
--------------+--------------
 paul         | paul
  </pre></div><div class="refsect1" id="id-1.9.3.177.8"><h2>Compatibilité</h2><p>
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
  </p></div><div class="refsect1" id="id-1.9.3.177.9"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="sql-set-role.html" title="SET ROLE"><span class="refentrytitle">SET ROLE</span></a></span></div></div></div></body></html>