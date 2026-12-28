---
title: "ALTER DOMAIN"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">ALTER DOMAIN</span><div class="supported-versions">Supported Versions: <a href="../18/sql-alterdomain.html">18</a> / <a href="../17/sql-alterdomain.html">17</a> / <strong>16</strong> / <a href="../15/sql-alterdomain.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-alterdefaultprivileges.html" title="ALTER DEFAULT PRIVILEGES"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> ALTER DEFAULT PRIVILEGES</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/sql-alterdomain.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-altereventtrigger.html" title="ALTER EVENT TRIGGER">ALTER EVENT TRIGGER <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-ALTERDOMAIN"></a><div class="titlepage"></div><a id="id-1.9.3.9.1" class="indexterm"></a></div>

## <span class="refentrytitle">ALTER DOMAIN</span>

<div class="pgContent"><p>
   ALTER DOMAIN
   — 
   Modifier la définition d'un domaine
  </p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">ALTER DOMAIN <em class="replaceable"><code>nom</code></em>
    { SET DEFAULT <em class="replaceable"><code>expression</code></em> | DROP DEFAULT }
ALTER DOMAIN <em class="replaceable"><code>nom</code></em>
    { SET | DROP } NOT NULL
ALTER DOMAIN <em class="replaceable"><code>nom</code></em>
    ADD <em class="replaceable"><code>contrainte_de_domaine</code></em> [ NOT VALID ]
ALTER DOMAIN <em class="replaceable"><code>nom</code></em>
    DROP CONSTRAINT [ IF EXISTS ] <em class="replaceable"><code>nom_de_contrainte</code></em> [ RESTRICT | CASCADE ]
ALTER DOMAIN <em class="replaceable"><code>nom</code></em>
     RENAME CONSTRAINT <em class="replaceable"><code>nom_de_contrainte</code></em> TO <em class="replaceable"><code>nouveau_nom_de_contrainte</code></em>
ALTER DOMAIN <em class="replaceable"><code>nom</code></em>
    VALIDATE CONSTRAINT <em class="replaceable"><code>nom_de_contrainte</code></em>
ALTER DOMAIN <em class="replaceable"><code>nom</code></em>
    OWNER TO { <em class="replaceable"><code>nouveau_propriétaire</code></em> | CURRENT_ROLE | CURRENT_USER | SESSION_USER }
ALTER DOMAIN <em class="replaceable"><code>nom</code></em>
    RENAME TO <em class="replaceable"><code>nouveau_nom</code></em>
ALTER DOMAIN <em class="replaceable"><code>nom</code></em>
    SET SCHEMA <em class="replaceable"><code>nouveau_schéma</code></em>

<span class="phrase">où <em class="replaceable"><code>contrainte_domaine</code></em>
vaut :</span>

[ CONSTRAINT <em class="replaceable"><code>nom_contrainte</code></em> ]
{ NOT NULL | CHECK (<em class="replaceable"><code>expression</code></em>) }
  </pre></div>

## Description { id="id-1.9.3.9.5" }

<div class="pgContent"><p>
   <code class="command">ALTER DOMAIN</code> modifie la définition d'un domaine.  Il
   existe plusieurs sous-formes :
  </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">SET</code>/<code class="literal">DROP DEFAULT</code></span></dt><dd><p>
      Ces formes positionnent ou suppriment la valeur par défaut d'un domaine.
      Les valeurs par défaut ne s'appliquent qu'aux commandes
      <code class="command">INSERT</code> ultérieures ; les colonnes d'une table qui
      utilisent déjà le domaine ne sont pas affectées.
     </p></dd><dt><span class="term"><code class="literal">SET</code>/<code class="literal">DROP NOT NULL</code></span></dt><dd><p>
      Ces formes agissent sur l'acceptation ou le rejet des valeurs NULL par un
      domaine.  <code class="literal">SET NOT NULL</code> ne peut être utilisé que si les
      colonnes qui utilisent le domaine contiennent des valeurs non nulles.
     </p></dd><dt><span class="term"><code class="literal">ADD <em class="replaceable"><code>contrainte_domaine</code></em> [ NOT VALID ]</code></span></dt><dd><p>
      Cette forme ajoute une nouvelle contrainte à un domaine.
      Lorsqu'une nouvelle contrainte est ajoutée à un
      domaine, toutes les colonnes utilisant ce domaine seront vérifiées avec
      cette nouvelle contrainte. Cette vérification initiale peut être annulée
      en ajoutant l'option <code class="literal">NOT VALID</code> lors de l'ajout de la
      nouvelle contrainte ; la contrainte pourra à nouveau être activée en
      utilisant la commande <code class="command">ALTER DOMAIN ... VALIDATE
      CONSTRAINT</code>.  Les lignes nouvellement ajoutées ou modifiées sont
      toujours vérifiées pour l'ensemble des contraintes, y compris celles
      marquées <code class="literal">NOT VALID</code>. À noter enfin que l'option
      <code class="literal">NOT VALID</code> n'est acceptée que pour les contraintes de
      type <code class="literal">CHECK</code>.
     </p></dd><dt><span class="term"><code class="literal">DROP CONSTRAINT [ IF EXISTS ]</code></span></dt><dd><p>
      Cette forme supprime les contraintes sur un domaine. Si l'option
      <code class="literal">IF EXISTS</code> est spécifiée et que la contrainte n'existe
      pas, aucune erreur n'est retournée. Dans ce cas, un simple message
      d'avertissement est retourné.
     </p></dd><dt><span class="term"><code class="literal">RENAME CONSTRAINT</code></span></dt><dd><p>
      Cette forme modifie le nom de la contrainte d'un domaine.
     </p></dd><dt><span class="term"><code class="literal">VALIDATE CONSTRAINT</code></span></dt><dd><p>
      Cette forme valide une contrainte ajoutée précédemment avec l'option
      <code class="literal">NOT VALID</code>, c'est-à-dire qu'elle vérifie que les valeurs
      de chaque colonne utilisant ce type domaine satisfont la contrainte
      spécifiée.
     </p></dd><dt><span class="term"><code class="literal">OWNER</code></span></dt><dd><p>
      Cette forme change le propriétaire du domaine.
     </p></dd><dt><span class="term"><code class="literal">RENAME</code></span></dt><dd><p>
      Cette forme modifie le nom du domaine.
     </p></dd><dt><span class="term"><code class="literal">SET SCHEMA</code></span></dt><dd><p>
      Cette forme change le schéma du domaine. Toute contrainte associée au
      domaine est déplacée dans le nouveau schéma.
     </p></dd></dl></div><p>
   Seul le propriétaire du domaine peut utiliser <code class="command">ALTER
   DOMAIN</code>. Pour modifier le schéma d'un domaine, le droit
   <code class="literal">CREATE</code> sur le nouveau schéma est également requis.
   Pour modifier le propriétaire, vous devez être capable d'utiliser
   <code class="literal">SET ROLE</code> vers le nouveau rôle propriétaire, et ce rôle
   doit avoir le droit <code class="literal">CREATE</code> sur le schéma du domaine.
   Ces restrictions assurent
   que la modification du propriétaire n'agissent pas au-delà de ce qui est
   réalisable en supprimant et en re-créant le domaine. Toutefois, un
   superutilisateur peut modifier le propriétaire de n'importe quel domaine.
  </p></div>

## Paramètres { id="id-1.9.3.9.6" }

<div class="pgContent"><p>
   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
       Le nom du domaine à modifier.
      </p></dd><dt><span class="term"><em class="replaceable"><code>contrainte_de_domaine</code></em></span></dt><dd><p>
       Nouvelle contrainte de domaine pour le domaine.
      </p></dd><dt><span class="term"><em class="replaceable"><code>nom_de_contrainte</code></em></span></dt><dd><p>
       Le nom d'une contrainte à supprimer ou renommer.
      </p></dd><dt><span class="term"><code class="literal">NOT VALID</code></span></dt><dd><p>
       Ne vérifie pas la validité de la contrainte appliquée aux valeurs des
       colonnes existantes.
      </p></dd><dt><span class="term"><code class="literal">CASCADE</code></span></dt><dd><p>
       Les objets qui dépendent de la contrainte sont automatiquement supprimés,
       ainsi que tous les objets dépendants de ces objets (voir <a class="xref" href="ddl-depend.html" title="5.14. Gestion des dépendances">Section 5.14</a>).
      </p></dd><dt><span class="term"><code class="literal">RESTRICT</code></span></dt><dd><p>
       La contrainte n'est pas supprimée si des objets en dépendent. C'est le
       comportement par défaut.
      </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_nom</code></em></span></dt><dd><p>
       Le nouveau nom du domaine.
      </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_nom_de_contrainte</code></em></span></dt><dd><p>
       Le nouveau nom de la contrainte.
      </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_propriétaire</code></em></span></dt><dd><p>
       Le nom de l'utilisateur nouveau propriétaire du domaine.
      </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_schéma</code></em></span></dt><dd><p>
       Le nouveau schéma du domaine.
      </p></dd></dl></div><p>
  </p></div>

## Notes { id="id-1.9.3.9.7" }

<div class="pgContent"><p>
   Bien que <code class="command">ALTER DOMAIN ADD CONSTRAINT</code> essaie de vérifier
   que les données existantes satisfont la nouvelle contrainte, le test n'est
   pas absolu, parce que la commande ne peut pas <span class="quote">« <span class="quote">voir</span> »</span> les lignes
   de la table qui sont nouvellement insérées ou mises à jour et dont la
   transaction n'est pas encore validée. S'il y a un risque que des opérations
   concurrentes puissent insérer des données ne satisfaisant pas la contrainte,
   la manière de procéder consiste à ajouter la contrainte avec l'option
   <code class="literal">NOT VALID</code>, valider (commit) cette commande, attendre
   jusqu'à ce que toutes les transactions démarrées avant cette validation aient
   terminé, et alors exécuter <code class="command">ALTER DOMAIN VALIDATE
   CONSTRAINT</code> pour chercher les données qui violeraient la contrainte.
   Cette méthode est fiable parce qu'une fois que la création de contrainte a
   fait l'objet d'un commit, il est garanti que les nouvelles transactions sont
   soumises à cette contrainte pour toute nouvelle valeur du type domaine.
  </p><p>
   Actuellement, <code class="command">ALTER DOMAIN ADD CONSTRAINT</code>, <code class="command">ALTER
   DOMAIN VALIDATE CONSTRAINT</code> et <code class="command">ALTER DOMAIN SET NOT
   NULL</code> échoueront si le domaine nommé ou tout domaine dérivé est
   utilisé pour une colonne de type conteneur (type composé, tableau ou
   intervalle) dans toute table de la base de données. Il se pourrait que cela
   soit amélioré pour vérifier la nouvelle contrainte sur ce type de colonnes
   intégrées.
  </p></div>

## Exemples { id="id-1.9.3.9.8" }

<div class="pgContent"><p>
   Ajouter une contrainte <code class="literal">NOT NULL</code> à un domaine :
   </p></div>

```sql
ALTER DOMAIN codezip SET NOT NULL;
```

<div class="pgContent"><p>
   Supprimer une contrainte <code class="literal">NOT NULL</code> d'un domaine :
   </p></div>

```sql
ALTER DOMAIN codezip DROP NOT NULL;
```

<div class="pgContent"><p>
  </p><p>
   Ajouter une contrainte de vérification à un domaine :
   </p></div>

```sql
ALTER DOMAIN codezip ADD CONSTRAINT verif_zip CHECK (char_length(VALUE) = 5);
```

<div class="pgContent"><p>
  </p><p>
   Supprimer une contrainte de vérification d'un domaine :
   </p></div>

```sql
ALTER DOMAIN codezip DROP CONSTRAINT verif_zip;
```

<div class="pgContent"><p>
  </p><p>
   Pour renommer une contrainte de vérification d'un domaine :
</p></div>

```sql
ALTER DOMAIN codezip RENAME CONSTRAINT verif_zip TO zip_verif;
   
```

<div class="pgContent"><p>
  </p><p>
   Déplacer le domaine dans un schéma différent :
   </p></div>

```sql
ALTER DOMAIN zipcode SET SCHEMA customers;
```

<div class="pgContent"><p>
  </p></div>

## Compatibilité { id="SQL-ALTERDOMAIN-COMPATIBILITY" }

<div class="pgContent"><p>
   <code class="command">ALTER DOMAIN</code> se conforme au standard
   <acronym class="acronym">SQL</acronym>, à l'exception des variantes <code class="literal">OWNER</code>,
   <code class="literal">RENAME</code>, <code class="literal">SET SCHEMA</code> et <code class="literal">VALIDATE
   CONSTRAINT</code>, qui sont des extensions
   <span class="productname">PostgreSQL</span>. L'option <code class="literal">NOT VALID</code>
   de la variante <code class="literal">ADD CONSTRAINT</code> est elle-aussi une extension
   de <span class="productname">PostgreSQL</span>.
  </p></div>

## Voir aussi { id="SQL-ALTERDOMAIN-SEE-ALSO" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-createdomain.html" title="CREATE DOMAIN"><span class="refentrytitle">CREATE DOMAIN</span></a>, <a class="xref" href="sql-dropdomain.html" title="DROP DOMAIN"><span class="refentrytitle">DROP DOMAIN</span></a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-alterdefaultprivileges.html" title="ALTER DEFAULT PRIVILEGES"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> ALTER DEFAULT PRIVILEGES</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/sql-alterdomain.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-altereventtrigger.html" title="ALTER EVENT TRIGGER">ALTER EVENT TRIGGER <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/sql-alterdomain.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/alter_domain.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
