---
title: "SET SESSION AUTHORIZATION"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">SET SESSION AUTHORIZATION</span><div class="supported-versions">Supported Versions: <a href="../18/sql-set-session-authorization.html">18</a> / <strong>17</strong> / <a href="../16/sql-set-session-authorization.html">16</a> / <a href="../15/sql-set-session-authorization.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-set-role.html" title="SET ROLE"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> SET ROLE</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/sql-set-session-authorization.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-set-transaction.html" title="SET TRANSACTION">SET TRANSACTION <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-SET-SESSION-AUTHORIZATION"></a><div class="titlepage"></div><a id="id-1.9.3.177.1" class="indexterm"></a></div>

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

```sql
SELECT SESSION_USER, CURRENT_USER;

 session_user | current_user
--------------+--------------
 peter        | peter

SET SESSION AUTHORIZATION 'paul';

SELECT SESSION_USER, CURRENT_USER;

 session_user | current_user
--------------+--------------
 paul         | paul
  
```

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

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-set-role.html" title="SET ROLE"><span class="refentrytitle">SET ROLE</span></a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-set-role.html" title="SET ROLE"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> SET ROLE</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/sql-set-session-authorization.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-set-transaction.html" title="SET TRANSACTION">SET TRANSACTION <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/sql-set-session-authorization.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/set_session_auth.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
