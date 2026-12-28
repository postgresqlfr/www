---
title: "CREATE COLLATION"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">CREATE COLLATION</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/sql-createcollation.html">17</a> / <a href="../16/sql-createcollation.html">16</a> / <a href="../15/sql-createcollation.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-createcast.html" title="CREATE CAST"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> CREATE CAST</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/sql-createcollation.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-createconversion.html" title="CREATE CONVERSION">CREATE CONVERSION <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-CREATECOLLATION"></a><div class="titlepage"></div><a id="id-1.9.3.59.1" class="indexterm"></a></div>

## <span class="refentrytitle">CREATE COLLATION</span>

<div class="pgContent"><p>CREATE COLLATION — définit une nouvelle collation</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
CREATE COLLATION [ IF NOT EXISTS ] <em class="replaceable"><code>nom</code></em> (
    [ LOCALE = <em class="replaceable"><code>locale</code></em>, ]
    [ LC_COLLATE = <em class="replaceable"><code>lc_collate</code></em>, ]
    [ LC_CTYPE = <em class="replaceable"><code>lc_ctype</code></em>, ]
    [ PROVIDER = <em class="replaceable"><code>provider</code></em>, ]
    [ DETERMINISTIC = <em class="replaceable"><code>boolean</code></em>, ]
    [ RULES = <em class="replaceable"><code>rules</code></em>, ]
    [ VERSION = <em class="replaceable"><code>version</code></em> ]
)
CREATE COLLATION [ IF NOT EXISTS ] <em class="replaceable"><code>nom</code></em> FROM <em class="replaceable"><code>collation_existante</code></em>
  </pre></div>

## Description { id="SQL-CREATECOLLATION-DESCRIPTION" }

<div class="pgContent"><p>
   <code class="command">CREATE COLLATION</code> définit une nouvelle collation utilisant
   la configuration de locale du système d'exploitation spécifiée
   ou par copie d'une collation existante.
  </p><p>
   Pour pouvoir créer une collation, vous devez posséder
   le privilège <code class="literal">CREATE</code> sur le schéma de destination.
  </p></div>

## Paramètres { id="id-1.9.3.59.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">IF NOT EXISTS</code></span></dt><dd><p>
      Ne renvoie pas d'erreur si une collation du même nom existe déjà.  Une
      note est affichée dans ce cas.  Veuillez noter qu'il n'y a aucune
      garantie que la collation existante ait quelque rapport que ce soit avec
      la collation qui aurait été créée.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom de la collation. Le nom de la collation peut être
      qualifié par le schéma. Si ce n'est pas le cas, la collation est définie
      dans le schéma courant. Le nom de la collation doit être unique au sein
      de ce schéma. (Le catalogue système peut contenir des collations de même nom
      pour d'autres encodages, mais ces dernières sont ignorées si l'encodage
      de la base de données ne correspond pas).
     </p></dd><dt><span class="term"><em class="replaceable"><code>locale</code></em></span></dt><dd><p>
      Le nom de la locale pour cette collation. Voir <a class="xref" href="collation.html#COLLATION-MANAGING-CREATE-LIBC" title="23.2.2.3.1. Collations libc">Section 23.2.2.3.1</a> et <a class="xref" href="collation.html#COLLATION-MANAGING-CREATE-ICU" title="23.2.2.3.2. Collations ICU">Section 23.2.2.3.2</a> pour les détails.
     </p><p>
      Si <em class="replaceable"><code>provider</code></em> vaut <code class="literal">libc</code>, c'est
      un raccourci pour configurer <code class="symbol">LC_COLLATE</code> et
      <code class="symbol">LC_CTYPE</code> à la fois. Si vous indiquez
      <em class="replaceable"><code>locale</code></em>, vous ne pouvez pas indiquer l'un de ces
      deux paramètres.
     </p><p>
      Si <em class="replaceable"><code>provider</code></em> vaut <code class="literal">builtin</code>,
      alors <em class="replaceable"><code>locale</code></em> doit être précisé et configuré
      à <code class="literal">C</code>, à <code class="literal">C.UTF-8</code> ou à
      <code class="literal">PG_UNICODE_FAST</code>.
     </p></dd><dt><span class="term"><em class="replaceable"><code>lc_collate</code></em></span></dt><dd><p>
      Si <em class="replaceable"><code>provider</code></em> vaut <code class="literal">libc</code>,
      utilise la locale du systèm d'exploitation pour la catégorie
      de locale <code class="symbol">LC_COLLATE</code>.
     </p></dd><dt><span class="term"><em class="replaceable"><code>lc_ctype</code></em></span></dt><dd><p>
      Si <em class="replaceable"><code>provider</code></em> vaut <code class="literal">libc</code>,
      utilise la locale du systèm d'exploitation pour la catégorie
      de locale <code class="symbol">LC_CTYPE</code>.
     </p></dd><dt><span class="term"><em class="replaceable"><code>provider</code></em></span></dt><dd><p>
      Spécifie le fournisseur à utiliser pour les services de locale associés
      à cette collation.  Les valeurs possibles sont :
      <code class="literal">builtin</code>,
      <code class="literal">icu</code><a id="id-1.9.3.59.6.2.6.2.1.3" class="indexterm"></a>
      (si le serveur a été compilé avec le support d'ICU) ou <code class="literal">libc</code>.
      <code class="literal">libc</code> est la valeur par défaut. Voir <a class="xref" href="locale.html#LOCALE-PROVIDERS" title="23.1.4. Fournisseurs de locale">Section 23.1.4</a> pour les détails.
     </p></dd><dt><span class="term"><code class="literal">DETERMINISTIC</code></span></dt><dd><p>
      Indique si la collation doit utiliser des comparaisons déterministes.
      La valeur par défaut est vraie. Une comparaison déterministe considère
      que les chaînes de caractères qui ne sont pas équivalentes à l'octet
      près ne sont pas égales, même si la comparaison logique a pour
      résultat qu'elles sont égales. PostgreSQL départage les égalités
      en utilisant une comparaison à l'octet.
      Une comparaison non déterministe peut faire que la collation est,
      par exemple, insensible à la casse ou aux accents. Pour cela, vous
      devez choisir une option <code class="literal">LOCALE</code> appropriée
      <span class="emphasis"><em>et</em></span> indiquer ici que la collation est non déterministe.
     </p><p>
      Les collations non déterministes sont supportées uniquement par
      le fournisseur ICU.
     </p></dd><dt><span class="term"><em class="replaceable"><code>rules</code></em></span></dt><dd><p>
       Indique des règles de collation supplémentaires pour personnaliser le
       comportement de la collation. Ceci est uniquement accepté par ICU. Voir
       <a class="xref" href="collation.html#ICU-TAILORING-RULES" title="23.2.3.4. Règles d'adaptation ICU">Section 23.2.3.4</a> pour les détails.
      </p></dd><dt><span class="term"><em class="replaceable"><code>version</code></em></span></dt><dd><p>
      Spécifie le texte de la version à stocker avec la collation.
      Normalement, ce paramètre devrait être omis, ce qui fera que la version
      sera calculée en fonction de la version courante de la collation telle
      que fournie par le système d'exploitation.  Cette option est prévue pour
      être utilisée par <code class="command">pg_upgrade</code> pour copier la version
      depuis une installation existante.
     </p><p>
      Voir aussi <a class="xref" href="sql-altercollation.html" title="ALTER COLLATION"><span class="refentrytitle">ALTER COLLATION</span></a> pour savoir comment
      gérer les incompatibilités de version de collations.
     </p></dd><dt><span class="term"><em class="replaceable"><code>collation_existante</code></em></span></dt><dd><p>
      Le nom d'une collation existante à copier. La nouvelle collation
      aura les mêmes propriétés que celle copiée, mais ce sera un objet
      indépendant.
     </p></dd></dl></div></div>

## Notes { id="SQL-CREATECOLLATION-NOTES" }

<div class="pgContent"><p>
   <code class="command">CREATE COLLATION</code> acquiert un verrou <code class="literal">SHARE ROW
    EXCLUSIVE</code>, qui est exclusif avec lui-même, sur le catalogue
   système <code class="structname">pg_collation</code>, de sorte qu'une seule
   commande <code class="command">CREATE COLLATION</code> peut s'exécuter à la fois.
  </p><p>
   Utilisez <code class="command">DROP COLLATION</code> pour supprimer une collation
   définie par l'utilisateur.
  </p><p>
   Voir <a class="xref" href="collation.html#COLLATION-CREATE" title="23.2.2.3. Créer de nouveaux objets de collation">Section 23.2.2.3</a> pour plus d'informations sur la
   création de collations.
  </p><p>
   Lors de l'utilisation du fournisseur de collation <code class="literal">libc</code>,
   la locale doit être applicable à l'encodage actuel de la base de données.
   Voir <a class="xref" href="sql-createdatabase.html" title="CREATE DATABASE"><span class="refentrytitle">CREATE DATABASE</span></a> pour les règles précises.
  </p></div>

## Exemples { id="SQL-CREATECOLLATION-EXAMPLES" }

<div class="pgContent"><p>
   Créer une collation à partir de la locale système
   <code class="literal">fr_FR.utf8</code>
   (en supposant que l'encodage de la base courante est <code class="literal">UTF8</code>):
   </p></div>

```sql
CREATE COLLATION french (locale = 'fr_FR.utf8');
   
```

<div class="pgContent"><p>
  </p><p>
   Pour créer une collation en utilisant le fournisseur ICU utilisant l'ordre
   de tri du carnet de téléphone allemand :
   </p></div>

```sql
CREATE COLLATION german_phonebook (provider = icu, locale = 'de-u-co-phonebk');
   
```

<div class="pgContent"><p>
  </p><p>
   Pour créer une collation en utilisant le fournisseur ICU, basé sur la locale
   ICU racine avec des règles personnalisées :
</p></div>

```sql
CREATE COLLATION custom (provider = icu, locale = 'und', rules = '&V << w <<< W');
```

<div class="pgContent"><p>
   Voir <a class="xref" href="collation.html#ICU-TAILORING-RULES" title="23.2.3.4. Règles d'adaptation ICU">Section 23.2.3.4</a> pour plus de détails et d'exemples
   sur la syntaxe des règles.
  </p><p>
   Créer une collation à partir d'une collation existante :
   </p></div>

```sql
CREATE COLLATION german FROM "de_DE";
   
```

<div class="pgContent"><p>
   Ceci peut être pratique pour pouvoir utiliser dans des applications des noms de collation
   indépendants du système d'exploitation.
  </p></div>

## Compatibilité { id="SQL-CREATECOLLATION-COMPAT" }

<div class="pgContent"><p>
   Dans le standard SQL se trouve un ordre <code class="command">CREATE COLLATION</code>, mais
   il est limité à la copie d'une collation existante. La syntaxe de création d'une
   nouvelle collation est une extension
   <span class="productname">PostgreSQL</span>.
  </p></div>

## Voir également { id="SQL-CREATECOLLATION-SEEALSO" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-altercollation.html" title="ALTER COLLATION"><span class="refentrytitle">ALTER COLLATION</span></a>, <a class="xref" href="sql-dropcollation.html" title="DROP COLLATION"><span class="refentrytitle">DROP COLLATION</span></a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-createcast.html" title="CREATE CAST"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> CREATE CAST</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/sql-createcollation.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-createconversion.html" title="CREATE CONVERSION">CREATE CONVERSION <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/sql-createcollation.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/create_collation.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
