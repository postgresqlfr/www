---
title: "SET ROLE"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">SET ROLE</span><div class="supported-versions">Supported Versions: <a href="../18/sql-set-role.html">18</a> / <strong>17</strong> / <a href="../16/sql-set-role.html">16</a> / <a href="../15/sql-set-role.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-set-constraints.html" title="SET CONSTRAINTS"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> SET CONSTRAINTS</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/sql-set-role.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-set-session-authorization.html" title="SET SESSION AUTHORIZATION">SET SESSION AUTHORIZATION <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-SET-ROLE"></a><div class="titlepage"></div><a id="id-1.9.3.176.1" class="indexterm"></a></div>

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

```sql
SELECT SESSION_USER, CURRENT_USER;

 session_user | current_user
--------------+--------------
 peter        | peter

SET ROLE 'paul';

SELECT SESSION_USER, CURRENT_USER;

 session_user | current_user
--------------+--------------
 peter        | paul
  
```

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

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-set-session-authorization.html" title="SET SESSION AUTHORIZATION"><span class="refentrytitle">SET SESSION AUTHORIZATION</span></a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-set-constraints.html" title="SET CONSTRAINTS"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> SET CONSTRAINTS</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/sql-set-role.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-set-session-authorization.html" title="SET SESSION AUTHORIZATION">SET SESSION AUTHORIZATION <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/sql-set-role.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/set_role.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
