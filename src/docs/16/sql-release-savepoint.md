---
title: "RELEASE SAVEPOINT"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">RELEASE SAVEPOINT</span><div class="supported-versions">Supported Versions: <a href="../18/sql-release-savepoint.html">18</a> / <a href="../17/sql-release-savepoint.html">17</a> / <strong>16</strong> / <a href="../15/sql-release-savepoint.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-reindex.html" title="REINDEX"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> REINDEX</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/sql-release-savepoint.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-reset.html" title="RESET">RESET <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-RELEASE-SAVEPOINT"></a><div class="titlepage"></div><a id="id-1.9.3.164.1" class="indexterm"></a><a id="id-1.9.3.164.2" class="indexterm"></a></div>

## <span class="refentrytitle">RELEASE SAVEPOINT</span>

<div class="pgContent"><p>RELEASE SAVEPOINT — relâche un point de sauvegarde précédemment défini</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">RELEASE [ SAVEPOINT ] <em class="replaceable"><code>nom_pointsauvegarde</code></em>
  </pre></div>

## Description { id="id-1.9.3.164.6" }

<div class="pgContent"><p>
   <code class="command">RELEASE SAVEPOINT</code> relâche le point de sauvegarde nommé
   et tous les points de sauvegardes actifs créés après le point de sauvegarde
   nommé. Il libère leurs ressources. Tous les changements réalisés après la
   création du point de sauvegarde qui n'étaient pas déjà annulés sont fusionnés
   dans la transaction ou le point de sauvegarde qui était actif quand le
   point de sauvegarde nommé a été créé. Les changements réalisés après
   <code class="command">RELEASE SAVEPOINT</code> feront aussi partie de cette transaction
   ou point de sauvegarde actif..
  </p><p>
   <code class="command">RELEASE SAVEPOINT</code> détruit aussi tous les points de
   sauvegarde créés ultérieurement au point de sauvegarde indiqué.
  </p></div>

## Paramètres { id="id-1.9.3.164.7" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom_pointsauvegarde</code></em></span></dt><dd><p>
      Le nom du point de sauvegarde à relâcher.
     </p></dd></dl></div></div>

## Notes { id="id-1.9.3.164.8" }

<div class="pgContent"><p>
   Spécifier un nom de point de sauvegarde qui n'a pas été défini est une erreur.
  </p><p>
   Il n'est pas possible de relâcher un point de sauvegarde lorsque la transaction
   est dans un état d'annulation ; pour ce faire, utilisez <a class="xref" href="sql-rollback-to.html" title="ROLLBACK TO SAVEPOINT"><span class="refentrytitle">ROLLBACK TO SAVEPOINT</span></a>.
  </p><p>
   Si plusieurs points de transaction ont le même nom, seul le plus récemment
   défini et non libéré est libéré. Des commandes répétées libéreront
   progressivement les anciens points de transaction.
  </p></div>

## Exemples { id="id-1.9.3.164.9" }

<div class="pgContent"><p>
   Pour établir puis relâcher un point de sauvegarde :
   </p></div>

```sql
BEGIN;
    INSERT INTO table1 VALUES (3);
    SAVEPOINT mon_pointsauvegarde;
    INSERT INTO table1 VALUES (4);
    RELEASE SAVEPOINT mon_pointsauvegarde;
COMMIT;
   
```

<div class="pgContent"><p>
   La transaction ci-dessus insère à la fois 3 et 4.
  </p><p>
   Un exemple plus complexe avec plusieurs sous-transactions imbriquées :
</p></div>

```sql
BEGIN;
    INSERT INTO table1 VALUES (1);
    SAVEPOINT sp1;
    INSERT INTO table1 VALUES (2);
    SAVEPOINT sp2;
    INSERT INTO table1 VALUES (3);
    RELEASE SAVEPOINT sp2;
    INSERT INTO table1 VALUES (4))); -- génère une erreur
```

<div class="pgContent"><p>
   Dans cet exemple, l'application demande de relâcher le point de sauvegarde
   <code class="literal">sp2</code>, qui a inséré 3. Ceci modifie le contexte de la
   transaction de l'insertion en <code class="literal">sp1</code>. Quand l'instruction
   qui essaie d'insérer la valeur 4 génère une erreur, l'insertion de 2 et 4
   est perdue parce qu'elles sont dans le même point de sauvegarde maintenant
   annulé, et la valeur 3 est dans le même contexte de transaction.
   L'application peut maintenant uniquement choisir une de ces deux commandes,
   car toutes les autres seront ignorées :
</p></div>

```sql
   ROLLBACK;
   ROLLBACK TO SAVEPOINT sp1;
```

<div class="pgContent"><p>
   Choisir <code class="command">ROLLBACK</code> annulera tout, ceci incluant la valeur
   1 alors que <code class="command">ROLLBACK TO SAVEPOINT sp1</code> retiendra la valeur
   1 et permettra à la transaction de continuer.
  </p></div>

## Compatibilité { id="id-1.9.3.164.10" }

<div class="pgContent"><p>
   Cette commande est conforme au standard <acronym class="acronym">SQL</acronym>. Le standard
   impose le mot clé <code class="literal">SAVEPOINT</code> mais
   <span class="productname">PostgreSQL</span> autorise son omission.
  </p></div>

## Voir aussi { id="id-1.9.3.164.11" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-begin.html" title="BEGIN"><span class="refentrytitle">BEGIN</span></a>, <a class="xref" href="sql-commit.html" title="COMMIT"><span class="refentrytitle">COMMIT</span></a>, <a class="xref" href="sql-rollback.html" title="ROLLBACK"><span class="refentrytitle">ROLLBACK</span></a>, <a class="xref" href="sql-rollback-to.html" title="ROLLBACK TO SAVEPOINT"><span class="refentrytitle">ROLLBACK TO SAVEPOINT</span></a>, <a class="xref" href="sql-savepoint.html" title="SAVEPOINT"><span class="refentrytitle">SAVEPOINT</span></a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-reindex.html" title="REINDEX"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> REINDEX</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/sql-release-savepoint.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-reset.html" title="RESET">RESET <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/sql-release-savepoint.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/release_savepoint.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
