---
title: "5.6. Colonnes système"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="ddl.html">Définition des données</a></span> » <span class="breadcrumb-node">Colonnes système</span><div class="supported-versions">Supported Versions: <a href="../18/ddl-system-columns.html">18</a> / <strong>17</strong> / <a href="../16/ddl-system-columns.html">16</a> / <a href="../15/ddl-system-columns.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="ddl-constraints.html" title="5.5. Contraintes"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 5.5. Contraintes</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="ddl.html" title="Chapitre 5. Définition des données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/ddl-system-columns.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="ddl-alter.html" title="5.7. Modification des tables">5.7. Modification des tables <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 5\.6\. Colonnes système { id="DDL-SYSTEM-COLUMNS" }

<div class="pgContent"><p>
   Chaque table contient plusieurs <em class="firstterm">colonnes système</em>
   implicitement définies par le système. De ce fait, leurs noms ne peuvent
   pas être utilisés comme noms de colonnes utilisateur (ces restrictions
   sont distinctes de celles sur l'utilisation de mot-clés ; mettre le
   nom entre guillemets ne permet pas d'échapper à cette règle). Il n'est pas
   vraiment utile de se préoccuper de ces colonnes, mais au minimum de savoir
   qu'elles existent.
  </p><a id="id-1.5.4.8.3" class="indexterm"></a><div class="variablelist"><dl class="variablelist"><dt id="DDL-SYSTEM-COLUMNS-TABLEOID"><span class="term"><code class="structfield">tableoid</code></span> <a href="#DDL-SYSTEM-COLUMNS-TABLEOID" class="id_link">#</a></dt><dd><a id="id-1.5.4.8.4.1.2.1" class="indexterm"></a><p>
      L'OID de la table contenant la ligne. Cette colonne est particulièrement
      utile pour les requêtes qui utilisent des tables partitionnées
      (voir <a class="xref" href="ddl-partitioning.html" title="5.12. Partitionnement de tables">Section 5.12</a>) ou des hiérarchies
      d'héritage (voir <a class="xref" href="ddl-inherit.html" title="5.11. L'héritage">Section 5.11</a>). En effet, il est
      difficile, en son absence, de savoir de quelle table provient une
      ligne. <code class="structfield">tableoid</code> peut être joint à la colonne
      <code class="structfield">oid</code> de <code class="structname">pg_class</code>
      pour obtenir le nom de la table.
     </p></dd><dt id="DDL-SYSTEM-COLUMNS-XMIN"><span class="term"><code class="structfield">xmin</code></span> <a href="#DDL-SYSTEM-COLUMNS-XMIN" class="id_link">#</a></dt><dd><a id="id-1.5.4.8.4.2.2.1" class="indexterm"></a><p>
      L'identifiant (ID) de la transaction qui a inséré cette version de la
      ligne. (Une version de ligne est un état individuel de la ligne ;
      toute mise à jour d'une ligne crée une nouvelle version de ligne pour
      la même ligne logique.)
     </p></dd><dt id="DDL-SYSTEM-COLUMNS-CMIN"><span class="term"><code class="structfield">cmin</code></span> <a href="#DDL-SYSTEM-COLUMNS-CMIN" class="id_link">#</a></dt><dd><a id="id-1.5.4.8.4.3.2.1" class="indexterm"></a><p>
      L'identifiant de commande (à partir de zéro) au sein de la transaction
      d'insertion.
     </p></dd><dt id="DDL-SYSTEM-COLUMNS-XMAX"><span class="term"><code class="structfield">xmax</code></span> <a href="#DDL-SYSTEM-COLUMNS-XMAX" class="id_link">#</a></dt><dd><a id="id-1.5.4.8.4.4.2.1" class="indexterm"></a><p>
      L'identifiant (ID) de la transaction de suppression, ou zéro pour une
      version de ligne non effacée. Il est possible que la colonne ne soit
      pas nulle pour une version de ligne visible ; cela indique
      habituellement que la transaction de suppression n'a pas été effectuée,
      ou qu'une tentative de suppression a été annulée.
     </p></dd><dt id="DDL-SYSTEM-COLUMNS-CMAX"><span class="term"><code class="structfield">cmax</code></span> <a href="#DDL-SYSTEM-COLUMNS-CMAX" class="id_link">#</a></dt><dd><a id="id-1.5.4.8.4.5.2.1" class="indexterm"></a><p>
      L'identifiant de commande au sein de la transaction de suppression, ou
      zéro.
     </p></dd><dt id="DDL-SYSTEM-COLUMNS-CTID"><span class="term"><code class="structfield">ctid</code></span> <a href="#DDL-SYSTEM-COLUMNS-CTID" class="id_link">#</a></dt><dd><a id="id-1.5.4.8.4.6.2.1" class="indexterm"></a><p>
      La localisation physique de la version de ligne au sein de sa table.
      Bien que le <code class="structfield">ctid</code> puisse être utilisé pour
      trouver la version de ligne très rapidement, le
      <code class="structfield">ctid</code> d'une ligne change si la ligne est
      actualisée ou déplacée par un <code class="command">VACUUM FULL</code>.
      <code class="structfield">ctid</code> ne doit pas être utilisé comme identifiant
      de ligne sur le long terme. Il est préférable d'utiliser la clé
      primaire pour identifier les lignes logiques.
     </p></dd></dl></div><p>
   Les identifiants de transaction sont des nombres sur 32 bits. Dans une base
   de données âgée, il est possible que les identifiants de transaction
   bouclent. Cela n'est pas un problème fatal avec des procédures de
   maintenance appropriées ; voir le <a class="xref" href="maintenance.html" title="Chapitre 24. Planifier les tâches de maintenance">Chapitre 24</a> pour
   les détails. Il est, en revanche, imprudent de considérer l'unicité des
   identifiants de transaction sur le long terme (plus d'un milliard de
   transactions).
  </p><p>
   Les identifiants de commande sont aussi des nombres sur 32 bits. Cela crée
   une limite dure de 2<sup>32</sup> (4 milliards) commandes
   <acronym class="acronym">SQL</acronym> au sein d'une unique transaction. En pratique,
   cette limite n'est pas un problème  --  la limite est sur le nombre de
   commandes <acronym class="acronym">SQL</acronym>, pas sur le nombre de lignes traitées. De
   plus, seules les commandes qui modifient réellement le contenu de la base
   de données consomment un identifiant de commande.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="ddl-constraints.html" title="5.5. Contraintes"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 5.5. Contraintes</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="ddl.html" title="Chapitre 5. Définition des données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/ddl-system-columns.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="ddl-alter.html" title="5.7. Modification des tables">5.7. Modification des tables <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/ddl-system-columns.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ddl.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
