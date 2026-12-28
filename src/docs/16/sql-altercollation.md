---
title: "ALTER COLLATION"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">ALTER COLLATION</span><div class="supported-versions">Supported Versions: <a href="../18/sql-altercollation.html">18</a> / <a href="../17/sql-altercollation.html">17</a> / <strong>16</strong> / <a href="../15/sql-altercollation.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-alteraggregate.html" title="ALTER AGGREGATE"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> ALTER AGGREGATE</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/sql-altercollation.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-alterconversion.html" title="ALTER CONVERSION">ALTER CONVERSION <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-ALTERCOLLATION"></a><div class="titlepage"></div><a id="id-1.9.3.5.1" class="indexterm"></a></div>

## <span class="refentrytitle">ALTER COLLATION</span>

<div class="pgContent"><p>ALTER COLLATION — modifie la définition d'une collation</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
ALTER COLLATION <em class="replaceable"><code>name</code></em> REFRESH VERSION

ALTER COLLATION <em class="replaceable"><code>nom</code></em> RENAME TO <em class="replaceable"><code>nouveau_nom</code></em>
ALTER COLLATION <em class="replaceable"><code>nom</code></em> OWNER TO { <em class="replaceable"><code>nouveau_propriétaire</code></em> | CURRENT_ROLE | CURRENT_USER | SESSION_USER }
ALTER COLLATION <em class="replaceable"><code>nom</code></em> SET SCHEMA <em class="replaceable"><code>nouveau_schéma</code></em>
  </pre></div>

## Description { id="id-1.9.3.5.5" }

<div class="pgContent"><p>
   <code class="command">ALTER COLLATION</code> modifie la définition d'une collation.
  </p><p>
   Vous devez être propriétaire de la collation pour utiliser <code class="command">ALTER
   COLLATION</code>.
   Pour modifier le propriétaire, vous devez être capable d'utiliser
   <code class="literal">SET ROLE</code> vers le nouveau rôle propriétaire, et le rôle
   doit avoir le droit <code class="literal">CREATE</code> sur le schéma de la collation.
   (Ces restrictions garantissent que, en modifiant le propriétaire,
   vous ne pouvez rien faire qui ne soit impossible en supprimant et en recréant
   la collation. De toute manière, un superutilisateur peut modifier le
   propriétaire de n'importe quelle collation.)
  </p></div>

## Paramètres { id="id-1.9.3.5.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom (éventuellement précédé par le schéma) d'une collation existante.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_nom</code></em></span></dt><dd><p>
      Le nouveau nom de la collation.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_propriétaire</code></em></span></dt><dd><p>
      Le nouveau propriétaire de la collation.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_schéma</code></em></span></dt><dd><p>
      Le nouveau schéma de la collation.
     </p></dd><dt><span class="term"><code class="literal">REFRESH VERSION</code></span></dt><dd><p>
      Met à jour la version de la collation.  Voir <a class="xref" href="sql-altercollation.html#SQL-ALTERCOLLATION-NOTES" title="Notes">Notes</a> ci-dessous.
     </p></dd></dl></div></div>

## Notes { id="SQL-ALTERCOLLATION-NOTES" }

<div class="pgContent"><p>
   Quand un objet de collation est créé, la version spécifique du fournisseur de
   la collation est enregistrée dans le catalogue système. Quand la collation
   est utilisée, la version courante est comparée à la version enregistrée, et
   un avertissement est émis en cas d'incompatibilité, par exemple :
   </p><pre class="screen">
WARNING:  collation "xx-x-icu" has version mismatch
DETAIL:  The collation in the database was created using version 1.2.3.4, but the operating system provides version 2.3.4.5.
HINT:  Rebuild all objects affected by this collation and run ALTER COLLATION pg_catalog."xx-x-icu" REFRESH VERSION, or build PostgreSQL with the right library version.
   </pre><p>
   Un changement dans des définitions de collations peut entraîner des
   corruptions d'index et d'autres problèmes, car le moteur de la base de
   données s'appuie sur le fait que les objets stockées ont un certain ordre. En
   général, cela devrait être évité, mais cela peut néanmoins arriver dans
   certaines circonstances légitimes, telles que la mise à jour d'un système
   d'exploitation vers une nouvelle version majeure ou comme l'utilisation de
   <code class="command">pg_upgrade</code> pour mettre à jour vers des binaires du serveur
   liés à une version plus récente d'ICU. Dans ces circonstances, tous les
   objets dépendants  de cette collation doivent être reconstruits, par exemple
   avec <code class="command">REINDEX</code>. Cette opération terminée, la version de la
   collation peut être rafraîchie avec la commande <code class="literal">ALTER COLLATION ...
   REFRESH VERSION</code>. Elle mettra à jour le catalogue système avec la
   version courante de la collation et l'avertissement ne s'affichera plus.
   Notez que la commande ne vérifie pas que tous les objets affectés ont été
   reconstruits correctement.
  </p><p>
   Avec les collations fournies par la <code class="literal">libc</code>, l'information
   sur la version est enregistrée sur les systèmes utilisant la bibliothèque C
   GNU (soit la plupart des systèmes sous Linux), sur FreeBSD, et Windows. Lors
   de l'utilisation de collations fournies par ICU, l'information de version est
   fournie par la bibliothèque ICU et est disponible sur toutes les plateformes.
  </p><div class="note"><h3 class="title">Note</h3><p>
    Si les collations utilisent la bibliothèque C GNU, la version de la
    bibliothèque C est utilisée comme proxy pour la version de la collation.
    Beaucoup de distributions Linux ne changent les définitions de collation que
    lors des mises à jour de la bibliothèque C. Cette approche pose problème,
    car les mainteneurs sont libres de rétroporter des définitions de collation
    récentes vers des versions anciennes de la bibliothèque C.
   </p><p>
    Si les collations utilisent celles de Windows, l'information de version
    n'est disponible que pour celles définies avec des étiquettes
    d'identification de langue BCP 47, par exemple
    <code class="literal">en-US</code>.
   </p></div><p>
   Pour la collation par défaut de la base, il existe une commande analogue
   appelée <code class="literal">ALTER DATABASE ... REFRESH COLLATION VERSION</code>.
  </p><p>
   La requête suivante peut être utilisée pour identifier toutes les collations
   de la base de données courante qui nécessitent d'être rafraîchies, ainsi que
   tous les objets qui en dépendent :
   </p></div>

```sql
SELECT pg_describe_object(refclassid, refobjid, refobjsubid) AS "Collation",
       pg_describe_object(classid, objid, objsubid) AS "Object"
  FROM pg_depend d JOIN pg_collation c
       ON refclassid = 'pg_collation'::regclass AND refobjid = c.oid
  WHERE c.collversion <> pg_collation_actual_version(c.oid)
  ORDER BY 1, 2;
```

<div class="pgContent"><p>
  </p></div>

## Exemples { id="id-1.9.3.5.8" }

<div class="pgContent"><p>
   Pour renommer la collation <code class="literal">de_DE</code> en
   <code class="literal">german</code> :
   </p></div>

```sql
ALTER COLLATION "de_DE" RENAME TO german;
   
```

<div class="pgContent"><p>
  </p><p>
   Pour changer le propriétaire la propriété de la collation
   <code class="literal">en_US</code> par <code class="literal">joe</code> :
   </p></div>

```sql
ALTER COLLATION "en_US" OWNER TO joe;
   
```

<div class="pgContent"><p>
  </p></div>

## Compatibilité { id="id-1.9.3.5.9" }

<div class="pgContent"><p>
   Il n'y a pas de commande <code class="command">ALTER COLLATION</code> dans le standard
   SQL.
  </p></div>

## Voir également { id="id-1.9.3.5.10" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-createcollation.html" title="CREATE COLLATION"><span class="refentrytitle">CREATE COLLATION</span></a>, <a class="xref" href="sql-dropcollation.html" title="DROP COLLATION"><span class="refentrytitle">DROP COLLATION</span></a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-alteraggregate.html" title="ALTER AGGREGATE"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> ALTER AGGREGATE</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/sql-altercollation.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-alterconversion.html" title="ALTER CONVERSION">ALTER CONVERSION <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/sql-altercollation.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/alter_collation.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
