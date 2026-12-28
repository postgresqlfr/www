---
title: "ALTER INDEX"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">ALTER INDEX</span><div class="supported-versions">Supported Versions: <a href="../18/sql-alterindex.html">18</a> / <a href="../17/sql-alterindex.html">17</a> / <strong>16</strong> / <a href="../15/sql-alterindex.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-altergroup.html" title="ALTER GROUP"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> ALTER GROUP</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/sql-alterindex.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-alterlanguage.html" title="ALTER LANGUAGE">ALTER LANGUAGE <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-ALTERINDEX"></a><div class="titlepage"></div><a id="id-1.9.3.16.1" class="indexterm"></a></div>

## <span class="refentrytitle">ALTER INDEX</span>

<div class="pgContent"><p>ALTER INDEX — Modifier la définition d'un index</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
ALTER INDEX [ IF EXISTS ] <em class="replaceable"><code>nom</code></em> RENAME TO <em class="replaceable"><code>nouveau_nom</code></em>
ALTER INDEX [ IF EXISTS ] <em class="replaceable"><code>nom</code></em> SET TABLESPACE <em class="replaceable"><code>nom_tablespace</code></em>
ALTER INDEX <em class="replaceable"><code>nom</code></em> ATTACH PARTITION <em class="replaceable"><code>nom_index</code></em>
ALTER INDEX <em class="replaceable"><code>nom</code></em> [ NO ] DEPENDS ON EXTENSION <em class="replaceable"><code>nom_extension</code></em>
ALTER INDEX [ IF EXISTS ] <em class="replaceable"><code>nom</code></em> SET ( <em class="replaceable"><code>paramètre_stockage</code></em> [= <em class="replaceable"><code>valeur</code></em>] [, ... ] )
ALTER INDEX [ IF EXISTS ] <em class="replaceable"><code>nom</code></em> RESET ( <em class="replaceable"><code>paramètre_stockage</code></em> [, ... ] )
ALTER INDEX [ IF EXISTS ] <em class="replaceable"><code>nom</code></em> ALTER [ COLUMN ] <em class="replaceable"><code>numéro_colonne</code></em>
    SET STATISTICS <em class="replaceable"><code>integer</code></em>
ALTER INDEX ALL IN TABLESPACE <em class="replaceable"><code>nom</code></em> [ OWNED BY <em class="replaceable"><code>nom_rôle</code></em> [, ... ] ]
    SET TABLESPACE <em class="replaceable"><code>nouveau_tablespace</code></em> [ NOWAIT ]
  </pre></div>

## Description { id="id-1.9.3.16.5" }

<div class="pgContent"><p>
   <code class="command">ALTER INDEX</code> modifie la définition d'un index.  Il y a
   plusieurs variantes décrites ci-dessous. Notez que le niveau de verrouillage
   requis peut différer entre chaque. Un verrou de niveau <code class="literal">ACCESS
   EXCLUSIVE</code> est pris, sauf exception dûment précisée. Lorsque
   plusieurs sous-commandes sont listées, le verrou pris sera le plus strict de
   l'ensemble des sous-commandes.

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">RENAME</code></span></dt><dd><p>
       La forme <code class="literal">RENAME</code> modifie le nom de l'index. Si l'index
       est associé avec une contrainte de table (soit <code class="literal">UNIQUE</code>,
       soit <code class="literal">PRIMARY KEY</code>, soit <code class="literal">EXCLUDE</code>), la
       contrainte est elle-aussi renommée. Cela n'a aucun effet sur les données
       stockées.
      </p><p>
       Le renommage d'index acquiert un verrou de niveau <code class="literal">SHARE UPDATE
       EXCLUSIVE</code>.
      </p></dd><dt><span class="term"><code class="literal">SET TABLESPACE</code></span></dt><dd><p>
       Cette forme remplace le tablespace de l'index par le tablespace spécifié
       et déplace les fichiers de données associés à l'index dans le nouveau
       tablespace. Pour modifier le tablespace d'un index, vous devez être le
       propriétaire de l'index et avoir le droit <code class="literal">CREATE</code> sur
       le nouveau tablespace. Toutes les index d'un tablespace de la base de
       données actuelle peuvent être déplacés en utilisant la forme <code class="literal">ALL
       IN TABLESPACE</code>, qui verrouillera tous les index à déplacer, puis
       les déplacera un par un. Cette forme supporte aussi la clause
       <code class="literal">OWNED BY</code>, qui ne déplacera que les index dont les
       propriétaires sont indiqués. Si l'option <code class="literal">NOWAIT</code> est
       spécifié, alors la commande échouera si elle est incapable de récupérer
       immédiatement tous les verrous requis. Notez que les catalogues systèmes
       ne seront pas déplacés par cette commande. Dans ce cas, il faut utiliser
       <code class="command">ALTER DATABASE</code> ou <code class="command">ALTER INDEX</code>. Voir
       aussi <a class="link" href="sql-createtablespace.html" title="CREATE TABLESPACE"><code class="command">CREATE
       TABLESPACE</code></a>.
      </p></dd><dt><span class="term"><code class="literal">ATTACH PARTITION <em class="replaceable"><code>nom_index</code></em></code></span></dt><dd><p>
       Attache l'index nommé (potentiellement qualifié du schéma) à l'index modifié.
       L'index nommé doit être sur une
       partition de la table contenant l'index à modifier et avoir une
       définition équivalente. Un index attaché ne peut pas être lui-même
       supprimé. Il sera automatiquement supprimé si son index parent est
       supprimé.
      </p><p>
       Si l'index nommé est déjà attaché à l'index modifié, la commande tentera
       de valider l'index parent si le parent n'est pas actuellement valide.
      </p></dd><dt><span class="term"><code class="literal">DEPENDS ON EXTENSION <em class="replaceable"><code>nom_extension</code></em></code><br /></span><span class="term"><code class="literal">NO DEPENDS ON EXTENSION <em class="replaceable"><code>nom_extension</code></em></code></span></dt><dd><p>
       Cette clause marque l'index comme dépendant de l'extension ou comme
       indépendant de l'extension si le mot-clé <code class="literal">NO</code> est
       ajouté. Un index dépendant d'une extension est automatiquement supprimé
       quand l'extension est supprimée.
      </p></dd><dt><span class="term"><code class="literal">SET ( <em class="replaceable"><code>paramètre_stockage</code></em> [= <em class="replaceable"><code>valeur</code></em>] [, ... ] )</code></span></dt><dd><p>
       Cette forme modifie un ou plusieurs paramètres spécifiques à la méthode
       d'indexage de cet index. Voir <a class="link" href="sql-createindex.html" title="CREATE INDEX"><code class="command">CREATE INDEX</code></a> pour les
       détails sur les paramètres disponibles. Notez que le contenu de l'index
       ne sera pas immédiatement modifié par cette commande ; suivant le
       paramètre, vous pourrez avoir besoin de reconstruire l'index avec <a class="link" href="sql-reindex.html" title="REINDEX"><code class="command">REINDEX</code></a> pour obtenir
       l'effet désiré.
      </p></dd><dt><span class="term"><code class="literal">ALTER [ COLUMN ] <em class="replaceable"><code>numéro_colonne</code></em> SET STATISTICS <em class="replaceable"><code>integer</code></em></code></span></dt><dd><p>
       Cette syntaxe configure la cible de récupération des statistiques par
       colonne pour les opérations <a class="link" href="sql-analyze.html" title="ANALYZE"><code class="command">ANALYZE</code></a> qui suivront,
       mais peut être utilisé seulement sur les colonnes d'index définies sous
       la forme d'une expression. Comme les expressions n'ont pas de nom unique,
       nous faisons référence à elles en utilisant le numéro ordinal de la
       colonne d'index. La cible peut être configurée sur l'intervalle 0 à
       10000. Une configuration à -1 annule l'ancienne configuration pour
       revenir à l'utilisation de la cible statistique par défaut du système
       (<a class="xref" href="runtime-config-query.html#GUC-DEFAULT-STATISTICS-TARGET">default_statistics_target</a>). Pour plus
       d'informations sur l'utilisation de statistiques par l'optimiseur de
       requêtes de <span class="productname">PostgreSQL</span>, référez-vous à <a class="xref" href="planner-stats.html" title="14.2. Statistiques utilisées par le planificateur">Section 14.2</a>.
      </p></dd><dt><span class="term"><code class="literal">SET ( <em class="replaceable"><code>paramètre_stockage</code></em> [= <em class="replaceable"><code>valeur</code></em>] [, ... ] )</code></span></dt><dd><p>
       Cette forme modifie un ou plusieurs paramètres spécifiques à la méthode
       d'indexage de cet index. Voir <a class="xref" href="sql-createindex.html" title="CREATE INDEX"><span class="refentrytitle">CREATE INDEX</span></a> pour les
       détails sur les paramètres disponibles. Notez que le contenu de l'index
       ne sera pas immédiatement modifié par cette commande ; suivant le
       paramètre, vous pouvez avoir besoin de reconstruire l'index avec <a class="xref" href="sql-reindex.html" title="REINDEX"><span class="refentrytitle">REINDEX</span></a> pour obtenir l'effet désiré.
      </p></dd><dt><span class="term"><code class="literal">RESET ( <em class="replaceable"><code>paramètre_stockage</code></em> [, ... ] )</code></span></dt><dd><p>
       Cette forme réinitialise un ou plusieurs paramètres de stockage
       spécifiques à la méthode d'indexage à leurs valeurs par défaut. Comme
       avec <code class="literal">SET</code>, un <code class="literal">REINDEX</code> peut être
       nécessaire pour mettre à jour l'index complètement.
      </p></dd></dl></div><p>
  </p></div>

## Paramètres { id="id-1.9.3.16.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">IF EXISTS</code></span></dt><dd><p>
      Ne retourne par d'erreur si l'index n'existe pas. Seul un message
      d'avertissement est retourné dans ce cas.
     </p></dd><dt><span class="term"><em class="replaceable"><code>numéro_colonne</code></em></span></dt><dd><p>
      Ce numéro fait référence à la position ordinale (de gauche à droite) de la
      colonne de l'index.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom de l'index à modifier (éventuellement qualifié du nom du schéma).
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_nom</code></em></span></dt><dd><p>
      Le nouveau nom de l'index.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_tablespace</code></em></span></dt><dd><p>
      Le nom du tablespace dans lequel déplacer l'index.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_extension</code></em></span></dt><dd><p>
      Le nom de l'extension dont l'index dépend.
     </p></dd><dt><span class="term"><em class="replaceable"><code>paramètre_stockage</code></em></span></dt><dd><p>
      Le nom du paramètre de stockage spécifique à la méthode d'indexage.
     </p></dd><dt><span class="term"><em class="replaceable"><code>valeur</code></em></span></dt><dd><p>
      La nouvelle valeur du paramètre de stockage spécifique à la méthode
      d'indexage. Cette valeur peut être un nombre ou une chaîne suivant le
      paramètre.
     </p></dd></dl></div></div>

## Notes { id="id-1.9.3.16.7" }

<div class="pgContent"><p>
   Ces opérations sont aussi possibles en utilisant <a class="link" href="sql-altertable.html" title="ALTER TABLE"><code class="command">ALTER TABLE</code></a>.
   <code class="command">ALTER INDEX</code> n'est en fait qu'un alias pour les formes
   d'<code class="command">ALTER TABLE</code> qui s'appliquent aux index.
  </p><p>
   Auparavant, il existait une variante <code class="command">ALTER INDEX OWNER</code>
   mais elle est maintenant ignorée (avec un message d'avertissement). Un index
   ne peut pas avoir un propriétaire différent de celui de la table. Modifier le
   propriétaire de la table modifie automatiquement celui de l'index.
  </p><p>
   Il est interdit de modifier toute partie d'un index du catalogue système.
  </p></div>

## Exemples { id="id-1.9.3.16.8" }

<div class="pgContent"><p>
   Renommer un index existant :
   </p></div>

```sql
ALTER INDEX distributeurs RENAME TO fournisseurs;
   
```

<div class="pgContent"><p>
  </p><p>
   Déplacer un index dans un autre tablespace :
   </p></div>

```sql
ALTER INDEX distributeurs SET TABLESPACE espacelogiquerapide;
   
```

<div class="pgContent"><p>
  </p><p>
   Pour modifier le facteur de remplissage d'un index (en supposant que la
   méthode d'indexage le supporte) :
   </p></div>

```sql
ALTER INDEX distributeurs SET (fillfactor = 75);
REINDEX INDEX distributeurs;
   
```

<div class="pgContent"><p>
   Configure la cible de récupération des statistiques pour un index sur
   expression :
   </p></div>

```sql
CREATE INDEX coord_idx ON measured (x, y, (z + t));
ALTER INDEX coord_idx ALTER COLUMN 3 SET STATISTICS 1000;
   
```

<div class="pgContent"><p>
  </p></div>

## Compatibilité { id="id-1.9.3.16.9" }

<div class="pgContent"><p>
   <code class="command">ALTER INDEX</code> est une extension
   <span class="productname">PostgreSQL</span>.
  </p></div>

## Voir aussi { id="id-1.9.3.16.10" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-createindex.html" title="CREATE INDEX"><span class="refentrytitle">CREATE INDEX</span></a>, <a class="xref" href="sql-reindex.html" title="REINDEX"><span class="refentrytitle">REINDEX</span></a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-altergroup.html" title="ALTER GROUP"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> ALTER GROUP</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/sql-alterindex.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-alterlanguage.html" title="ALTER LANGUAGE">ALTER LANGUAGE <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/sql-alterindex.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/alter_index.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
