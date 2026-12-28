---
title: "ROLLBACK TO SAVEPOINT"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">ROLLBACK TO SAVEPOINT</span><div class="supported-versions">Supported Versions: <a href="../18/sql-rollback-to.html">18</a> / <strong>17</strong> / <a href="../16/sql-rollback-to.html">16</a> / <a href="../15/sql-rollback-to.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-rollback-prepared.html" title="ROLLBACK PREPARED"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> ROLLBACK PREPARED</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/sql-rollback-to.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-savepoint.html" title="SAVEPOINT">SAVEPOINT <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-ROLLBACK-TO"></a><div class="titlepage"></div><a id="id-1.9.3.169.1" class="indexterm"></a><a id="id-1.9.3.169.2" class="indexterm"></a></div>

## <span class="refentrytitle">ROLLBACK TO SAVEPOINT</span>

<div class="pgContent"><p>ROLLBACK TO SAVEPOINT — annule les instructions jusqu'au point de sauvegarde</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">ROLLBACK [ WORK | TRANSACTION ] TO [ SAVEPOINT ] <em class="replaceable"><code>nom_pointsauvegarde</code></em>
  </pre></div>

## Description { id="id-1.9.3.169.6" }

<div class="pgContent"><p>
   Annule toutes les commandes qui ont été exécutées après l'établissement du
   point de sauvegarde, puis démarre une nouvelle sous-transactiona au même
   niveau de transaction. Le point de sauvegarde reste valide. Il est possible d'y
   d'y revenir encore si cela s'avérait nécessaire.
  </p><p>
   <code class="command">ROLLBACK TO SAVEPOINT</code> détruit implicitement tous les points de
   sauvegarde établis après le point de sauvegarde indiqué.
  </p></div>

## Paramètres { id="id-1.9.3.169.7" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom_pointsauvegarde</code></em></span></dt><dd><p>
      Le point de sauvegarde où retourner.
     </p></dd></dl></div></div>

## Notes { id="id-1.9.3.169.8" }

<div class="pgContent"><p>
   <a class="link" href="sql-release-savepoint.html" title="RELEASE SAVEPOINT"><code class="command">RELEASE SAVEPOINT</code></a>
   est utilisé pour détruire un point de sauvegarde
   sans annuler les effets de commandes exécutées après son établissement.
  </p><p>
   Spécifier un nom de point de sauvegarde inexistant est une erreur.
  </p><p>
   Les curseurs ont un comportement quelque peu non transactionnel en ce qui
   concerne les points de sauvegarde. Tout curseur ouvert à l'intérieur d'un
   point de sauvegarde est fermé lorsque le point de sauvegarde est rejoint.
   Si un curseur précédemment ouvert est affecté par une commande
   <code class="command">FETCH</code> ou <code class="command">MOVE</code> à l'intérieur d'un
   point de sauvegarde rejoint par la suite, la position du curseur reste
   celle obtenue par <code class="command">FETCH</code> (c'est-à-dire que le déplacement
   du curseur dû au <code class="command">FETCH</code> n'est pas annulé). La fermeture
   d'un curseur n'est pas non plus remise en cause par une annulation.
   Néanmoins, certains effets de bord causés par la requête du curseur (comme
   les effets de bord des fonctions volatiles appelées par la requête)
   <span class="emphasis"><em>sont</em></span> annulés s'ils surviennent lors d'un point de
   sauvegarde qui est annulé plus tard. Un curseur dont l'exécution provoque
   l'annulation d'une transaction est placé dans un état non exécutable. De ce
   fait, alors même que la transaction peut être restaurée par
   <code class="command">ROLLBACK TO SAVEPOINT</code>, le curseur ne peut plus être
   utilisé.
  </p></div>

## Exemples { id="id-1.9.3.169.9" }

<div class="pgContent"><p>
   Pour annuler les effets des commandes exécutées après l'établissement de
   <code class="literal">mon_pointsauvegarde</code> :
   </p></div>

```sql
ROLLBACK TO SAVEPOINT mon_pointsauvegarde;
   
```

<div class="pgContent"><p>
  </p><p>
   La position d'un curseur n'est pas affectée par l'annulation des points
   de sauvegarde :
   </p></div>

```sql
BEGIN;

DECLARE foo CURSOR FOR SELECT 1 UNION SELECT 2;

SAVEPOINT foo;

FETCH 1 FROM foo;
 ?column?
----------
        1

ROLLBACK TO SAVEPOINT foo;

FETCH 1 FROM foo;
 ?column?
----------
        2

COMMIT;
   
```

<div class="pgContent"><p>
  </p></div>

## Compatibilité { id="id-1.9.3.169.10" }

<div class="pgContent"><p>
   Le standard <acronym class="acronym">SQL</acronym> spécifie que le mot clé
   <code class="literal">SAVEPOINT</code> est obligatoire mais <span class="productname">PostgreSQL</span>
   et <span class="productname">Oracle</span> autorisent son omission.
   SQL n'autorise que <code class="literal">WORK</code>, pas <code class="literal">TRANSACTION</code>, après
   <code class="literal">ROLLBACK</code>. De plus, SQL dispose d'une clause optionnelle
   <code class="literal">AND [ NO ] CHAIN</code> qui n'est actuellement pas supportée par
   <span class="productname">PostgreSQL</span>. Pour le reste, cette commande est conforme au standard
   SQL.
  </p></div>

## Voir aussi { id="id-1.9.3.169.11" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-begin.html" title="BEGIN"><span class="refentrytitle">BEGIN</span></a>, <a class="xref" href="sql-commit.html" title="COMMIT"><span class="refentrytitle">COMMIT</span></a>, <a class="xref" href="sql-release-savepoint.html" title="RELEASE SAVEPOINT"><span class="refentrytitle">RELEASE SAVEPOINT</span></a>, <a class="xref" href="sql-rollback.html" title="ROLLBACK"><span class="refentrytitle">ROLLBACK</span></a>, <a class="xref" href="sql-savepoint.html" title="SAVEPOINT"><span class="refentrytitle">SAVEPOINT</span></a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-rollback-prepared.html" title="ROLLBACK PREPARED"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> ROLLBACK PREPARED</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/sql-rollback-to.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-savepoint.html" title="SAVEPOINT">SAVEPOINT <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/sql-rollback-to.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/rollback_to.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
