---
title: "5.4. Colonnes générées"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="ddl.html">Définition des données</a></span> » <span class="breadcrumb-node">Colonnes générées</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/ddl-generated-columns.html">17</a> / <a href="../16/ddl-generated-columns.html">16</a> / <a href="../15/ddl-generated-columns.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="ddl-identity-columns.html" title="5.3. Colonnes d&#x27;identité"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 5.3. Colonnes d&#x27;identité</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="ddl.html" title="Chapitre 5. Définition des données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/ddl-generated-columns.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="ddl-constraints.html" title="5.5. Contraintes">5.5. Contraintes <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 5\.4\. Colonnes générées { id="DDL-GENERATED-COLUMNS" }

<div class="pgContent"><a id="id-1.5.4.6.2" class="indexterm"></a><p>
   Une colonne générée est une colonne spéciale, toujours calculée à partir
   d'autres colonnes. Elle est donc aux colonnes ce qu'une vue est aux
   tables. Il y a deux types de colonnes générées : stockée et
   virtuelle. Une colonne générée stockée est calculée quand elle est écrite
   (insérée ou mise à jour) et occupe de l'espace de stockage comme si elle
   était une colonne normale. Une colonne virtuelle générée n'occupe pas
   d'espace et est calculée à la lecture. Une colonne générée virtuelle est
   donc équivalente à une vue, et une colonne générée stockée est équivalente
   à une vue matérialisée (sauf qu'elle sera toujours mise à jour automatiquement).
  </p><p>
   Pour créer une colonne générée, utilisez la clause <code class="literal">GENERATED
   ALWAYS AS</code> de la commande <code class="command">CREATE TABLE</code>, par
   exemple :

   </p></div>

```sql
CREATE TABLE people (
    ...,
    height_cm numeric,
    height_in numeric GENERATED ALWAYS AS (height_cm / 2.54)
);
```

<div class="pgContent"><p>

   Une colonne générée est par défaut de type virtuel.
   Utilisez les mots-clés <code class="literal">VIRTUAL</code> ou <code class="literal">STORED</code>
   pour rendre le choix explicite.
   Voir <a class="xref" href="sql-createtable.html" title="CREATE TABLE"><span class="refentrytitle">CREATE TABLE</span></a> pour plus de détails.
  </p><p>
   On ne peut écrire directement dans une colonne générée. Une valeur ne peut
   pas y être affectée dans les commandes <code class="command">INSERT</code> ou
   <code class="command">UPDATE</code>, mais le mot-clé <code class="literal">DEFAULT</code> peut
   l'être.
  </p><p>

   Voyons les différences entre une colonne avec une valeur par défaut et une
   colonne générée. La colonne par défaut est calculée une seule fois à la
   première insertion de la ligne si aucune autre valeur n'est fournie ;
   une colonne générée est mise à jour à chaque fois que la ligne change et
   on ne peut y déroger. Une valeur par défaut d'une colonne ne peut se
   référer à d'autres colonnes de la table ; mais c'est ce que fait
   normalement une expression générée. Une valeur par défaut d'une colonne
   peut utiliser des fonctions volatiles, par exemple
   <code class="literal">random()</code> ou des fonctions se référant au temps
   actuel ; ce n'est pas permis pour les colonnes générées.
  </p><p>
   Il existe plusieurs restrictions dans la définition des colonnes générées
   et des tables qui les utilisent :

   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
      L'expression pour générer les valeurs ne peut utiliser que des fonctions
      immutables, ne peut pas utiliser de sous-requêtes, ni référencer
      d'aucune manière quoi que ce soit hors de la ligne en cours.
     </p></li><li class="listitem"><p>
      Une expression ne peut référencer une autre colonne générée.
     </p></li><li class="listitem"><p>
      Une expression ne peut référencer une colonne système, sauf
      <code class="varname">tableoid</code>.
     </p></li><li class="listitem"><p>
      Une colonne virtuelle générée ne peut pas avoir un type défini par
      l'utilisateur, et l'expression de génération d'une colonne virtuelle
      générée ne doit pas référencer des fonctions ou types définis par un
      utilisateur. Autrement dit, elle peut seulement utiliser des fonctions
      et types natifs. Ceci s'applique aussi indirectement, par exemple aux
      fonctions ou types utilisés par des opérateurs ou conversions. (Cette
      restriction n'existe pas pour les colonnes générées stockées.)
     </p></li><li class="listitem"><p>
      Une colonne générée ne peut avoir une valeur par défaut ou être
      définie comme colonne identité.
     </p></li><li class="listitem"><p>
      Une colonne générée ne peut faire partie d'une clé de partitionnement.
     </p></li><li class="listitem"><p>
      Les tables distantes peuvent porter des colonnes générées. Voir <a class="xref" href="sql-createforeigntable.html" title="CREATE FOREIGN TABLE"><span class="refentrytitle">CREATE FOREIGN TABLE</span></a> pour les détails.
     </p></li><li class="listitem"><p>Pour l'héritage et le partitionnement :</p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: circle; "><li class="listitem"><p>
        Si une colonne parent est une colonne générée, la colonne enfant doit
        aussi être une colonne générée de même type (stockée ou virtuelle).
        Néanmoins, la colonne enfant peut
        avoir une expression de génération différente.
       </p><p>
        Pour les colonnes générées stockées,
        lors de l'insertion ou de la mise à jour d'une ligne,
        l'expression de génération réellement appliquée est celle associée à la table
        contenant physiquement la ligne. (Ceci est contraire au comportement
        pour la valeur par défaut d'une colonne : pour ces dernières,
        la valeur par défaut appliquée est celle associée avec la table nommée
        dans la requête.) Pour les colonnes générées virtuelles,
        l'expression de génération de la table nommée dans la requête
        s'applique lors de la lecture de la table.
       </p></li><li class="listitem"><p>
        Si une colonne parent n'est pas une colonne générée, sa colonne enfant
        ne doit pas non plus être une colonne générée.
       </p></li><li class="listitem"><p>
        Pour les tables héritées, si vous écrivez une définition de colonne
        de la table enfant sans clause
        <code class="literal">GENERATED</code> dans <code class="command">CREATE TABLE
        ... INHERITS</code>, alors sa clause <code class="literal">GENERATED</code>
        sera automatiquement copiée du parent. <code class="command">ALTER TABLE
        ... INHERIT</code> insistera que les colonnes parents et enfants
        correspondant déjà au statut de génération, mais il n'obligera pas
        à ce que les expressions de génération correspondent.
       </p></li><li class="listitem"><p>
        De façon similaire pour les tables partitionnées, si vous écrivez la
        définition d'une colonne enfant sans la clause
        <code class="literal">GENERATED</code> clause dans
        <code class="command">CREATE TABLE ... PARTITION OF</code>, alors la clause
        <code class="literal">GENERATED</code> sera automatiquement copiée du parent.
        <code class="command">ALTER TABLE ... ATTACH PARTITION</code> insistera pour
        que les colonnes parents et enfants correspondent déjà au niveau
        du statut de génération, mais il ne reclamera pas que les expressions
        de génération correspondent.
       </p></li><li class="listitem"><p>
        Dans le cas de plusieurs héritages, si une des colonnes parents est une
        colonne générée, alors toutes les colonnes parents doivent être des
        colonnes générées. Si elles n'ont pas toutes la même expression de génération, alors l'expression désirée pour l'enfant doit être indiquée
        explicitement.
       </p></li></ul></div></li></ul></div><p>
  </p><p>
   D'autres considérations s'appliquent à l'utilisation des colonnes
   générées.

   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
      Les colonnes générées maintiennent les droits d'accès séparément des
      colonnes sur lesquelles elles sont basées. On peut donc s'arranger pour
      qu'un rôle défini puisse lire une colonne générée mais pas la colonne
      de base sous-jacente.
     </p><p>
      Pour les colonnes générées virtuelles, ce n'est complètement sécurisé que si
      la génération utilise des fonctions <span class="foreignphrase"><em class="foreignphrase">leakproofs</em></span>
      (voir <a class="xref" href="sql-createfunction.html" title="CREATE FUNCTION"><span class="refentrytitle">CREATE FUNCTION</span></a>), mais ce n'est pas imposé par le système.
     </p></li><li class="listitem"><p>
      Les privilèges des fonctions utilisées dans les expressions de génération
      sont contrôlées au moment où la fonction est exécutée, à l'écriture
      ou à la lecture, comme si l'expression avait été appelée directement
      depuis la requête utilisant la colonne générée.
      L'utilisateur d'une colonne générée doit avoir la permission d'appeler
      toutes les fonctions utilisées par l'expression de génération.
      Les fonctions au sein de celle-ci sont exécutées avec les privilèges
      de l'utilisateur exécutant la requête ou le propriétaire de la fonction,
      selon que la fonction est définie <code class="literal">SECURITY INVOKER</code>
      ou <code class="literal">SECURITY DEFINER</code>.
      
     </p></li><li class="listitem"><p>
      Conceptuellement, les colonnes générées sont mises à jour après le
      déclenchement des triggers <code class="literal">BEFORE</code>. Les changements
      dans les colonnes de base au sein d'un trigger
      <code class="literal">BEFORE</code> seront donc répercutés dans les colonnes
      générées. Mais à l'inverse, il n'est pas permis d'accéder aux colonnes
      générées dans les triggers <code class="literal">BEFORE</code>.
     </p></li><li class="listitem"><p>
      Les colonnes générées peuvent être répliquées lors d'une réplication
      logique grâce au paramètre
      <a class="link" href="sql-createpublication.html#SQL-CREATEPUBLICATION-PARAMS-WITH-PUBLISH-GENERATED-COLUMNS">
      <code class="literal">publish_generated_columns</code>  </a>
      de <code class="command">CREATE PUBLICATION</code>,
      ou en les incluant dans la liste de colonnes de la commande
      <code class="command">CREATE PUBLICATION</code>.
      Pour le moment, ce n'est supporté que pour les colonnes
      générées stockées.
      Voir <a class="xref" href="logical-replication-gencols.html" title="29.6. Réplication d'une colonne générée">Section 29.6</a> pour les détails.
     </p></li></ul></div><p>
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="ddl-identity-columns.html" title="5.3. Colonnes d&#x27;identité"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 5.3. Colonnes d&#x27;identité</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="ddl.html" title="Chapitre 5. Définition des données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/ddl-generated-columns.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="ddl-constraints.html" title="5.5. Contraintes">5.5. Contraintes <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/ddl-generated-columns.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ddl.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
