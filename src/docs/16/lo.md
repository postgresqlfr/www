---
title: "F.22. lo -- gérer les Large Objects"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-node">lo  --  gérer les Large Objects</span><div class="supported-versions">Supported Versions: <a href="../18/lo.html">18</a> / <a href="../17/lo.html">17</a> / <strong>16</strong> / <a href="../15/lo.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="isn.html" title="F.21. isn  --  types de données pour les nombres du standard international
  (ISBN, EAN, UPC, etc.)"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> F.21. isn  --  types de données pour les nombres du standard international
  (ISBN, EAN, UPC, etc.)</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/lo.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="ltree.html" title="F.23. ltree  --  type de données hiérarchique style arbre">F.23. ltree  --  type de données hiérarchique style arbre <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## F\.22\. lo \-\- gérer les Large Objects { id="LO" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="lo.html#LO-RATIONALE">F.22.1. Aperçu</a></span></dt><dt><span class="sect2"><a href="lo.html#LO-HOW-TO-USE">F.22.2. Comment l'utiliser</a></span></dt><dt><span class="sect2"><a href="lo.html#LO-LIMITATIONS">F.22.3. Limites</a></span></dt><dt><span class="sect2"><a href="lo.html#LO-AUTHOR">F.22.4. Auteur</a></span></dt></dl></div><a id="id-1.11.7.33.2" class="indexterm"></a><p>
  Le module <code class="filename">lo</code> ajoute un support des « Large
  Objects » (aussi appelé LO ou BLOB). Il inclut le type de données
  <code class="type">lo</code> et un trigger <code class="function">lo_manage</code>.
 </p><p>
  Ce module est considéré comme <span class="quote">« <span class="quote">trusted</span> »</span>, ce qui signifie qu'il
  peut être installé par des utilisateurs simples (sans attribut
  <code class="literal">SUPERUSER</code>) et qui ont l'attribut <code class="literal">CREATE</code>
  sur la base de données courante.
 </p></div>

### F\.22\.1\. Aperçu { id="LO-RATIONALE" }

<div class="pgContent"><p>
   Un des problèmes avec le pilote JDBC (mais cela affecte aussi le pilote
   ODBC) est que la spécification suppose que les références aux BLOB (Binary
   Large OBject) sont stockées dans une table et que, si une entrée est
   modifiée, le BLOB associé est supprimé de cette base.
  </p><p>
   En l'état actuel de <span class="productname">PostgreSQL</span>, ceci n'arrive
   pas. Les <span class="quote">« <span class="quote">Large Objects</span> »</span> sont traités comme des objets
   propres ; une entrée de table peut référencer un <span class="quote">« <span class="quote">Large
    Object</span> »</span> par son OID, mais plusieurs tables peuvent référencer le
   même OID. Donc, le système ne supprime pas un <span class="quote">« <span class="quote">Large Object</span> »</span>
   simplement parce que vous modifiez ou supprimez une entrée contenant un tel
   OID.
  </p><p>
   Ceci n'est pas un problème pour les applications spécifiques à
   <span class="productname">PostgreSQL</span> mais un code standard utilisant JDBC
   ou ODBC ne supprimera pas ces objets, ceci aboutissant à des <span class="quote">« <span class="quote">Large
    Objects</span> »</span> orphelins  --  des objets qui ne sont référencés par
   personne et occupant de la place.
  </p><p>
   Le module <code class="filename">lo</code> permet de corriger ceci en attachant un
   trigger aux tables contenant des colonnes de référence des LO. Le trigger
   fait essentiellement un <code class="function">lo_unlink</code> quand vous supprimez
   ou modifiez une valeur référencée un <span class="quote">« <span class="quote">Large Object</span> »</span>. Quand vous
   utilisez ce trigger, vous supposez que, dans toute la base de données, il
   n'existe qu'une seule référence d'un <span class="quote">« <span class="quote">Large Object</span> »</span> référencé
   dans une colonne contrôlée par un trigger !
  </p><p>
   Le module fournit aussi un type de données <code class="type">lo</code>, qui n'est qu'un
   <a class="glossterm" href="glossary.html#GLOSSARY-DOMAIN"><em class="glossterm"><a class="glossterm" href="glossary.html#GLOSSARY-DOMAIN" title="Domain">domaine</a></em></a>
   sur le type <code class="type">oid</code>. Il est utile pour différencier les
   colonnes de la base qui contiennent des références d'objet de ceux qui
   contiennent des OID sur d'autres choses. Vous n'avez pas besoin d'utiliser
   le type <code class="type">lo</code> pour utiliser le trigger mais cela facilite le
   travail pour garder la trace des colonnes de votre base qui représentent
   des <span class="quote">« <span class="quote">Large Objects</span> »</span> que vous gérez avec le trigger. Une rumeur
   dit aussi que le pilote ODBC a du mal si vous n'utilisez pas le type
   <code class="type">lo</code> pour les colonnes BLOB.
  </p></div>

### F\.22\.2\. Comment l'utiliser { id="LO-HOW-TO-USE" }

<div class="pgContent"><p>
   Voici un exemple d'utilisation :
  </p></div>

```sql
   CREATE TABLE image (title TEXT, raster lo);

   CREATE TRIGGER t_raster BEFORE UPDATE OR DELETE ON image
     FOR EACH ROW EXECUTE FUNCTION lo_manage(raster);
  
```

<div class="pgContent"><p>
   Pour chaque colonne qui contiendra des références uniques aux <span class="quote">« <span class="quote">Large
    Objects</span> »</span>, créez un trigger <code class="literal">BEFORE UPDATE OR
    DELETE</code> trigger, et donnez le nom de la colonne comme argument du
   trigger. Vous pouvez aussi restreindre le trigger pour ne s'exécuter que
   sur les mises à jour de la colonne en utilisant <code class="literal">BEFORE UPDATE
    OF</code> <em class="replaceable"><code>nom_colonne</code></em>. Si
   vous avez plusieurs colonnes <code class="type">lo</code> dans la même table, créez un
   trigger séparé pour chacune en vous souvenant de donner un nom différent à
   chaque trigger sur la même table.
  </p></div>

### F\.22\.3\. Limites { id="LO-LIMITATIONS" }

<div class="pgContent"><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
     Supprimer une table résultera quand même en des objets orphelins pour
     tous les objets qu'elle contient, car le trigger n'est pas exécuté. Vous
     pouvez éviter ceci en faisant précéder le <code class="command">DROP TABLE</code>
     avec <code class="command">DELETE FROM <em class="replaceable"><code>table</code></em></code>.
    </p><p>
     <code class="command">TRUNCATE</code> présente le même danger.
    </p><p>
     Si vous avez déjà, ou suspectez avoir, des <span class="quote">« <span class="quote">Large Objects</span> »</span>
     orphelins, voir le module <a class="xref" href="vacuumlo.html" title="vacuumlo"><span class="refentrytitle"><span class="application">vacuumlo</span></span></a> (<a class="xref" href="vacuumlo.html" title="vacuumlo"><span class="refentrytitle"><span class="application">vacuumlo</span></span></a>) pour vous aider à les nettoyer. Une bonne idée est
     d'exécuter <span class="application">vacuumlo</span> occasionnellement pour
     s'assurer du ménage réalisé par le trigger
     <code class="function">lo_manage</code>.
    </p></li><li class="listitem"><p>
     Quelques interfaces peuvent créer leurs propres tables et n'ajouteront pas
     les triggers associés. De plus, les utilisateurs peuvent oublier de créer
     les triggers, ou ne pas savoir le faire.
    </p></li></ul></div></div>

### F\.22\.4\. Auteur { id="LO-AUTHOR" }

<div class="pgContent"><p>
   Peter Mount <code class="email">&lt;<a class="email" href="mailto:peter@retep.org.uk">peter@retep.org.uk</a>&gt;</code>
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="isn.html" title="F.21. isn  --  types de données pour les nombres du standard international
  (ISBN, EAN, UPC, etc.)"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> F.21. isn  --  types de données pour les nombres du standard international
  (ISBN, EAN, UPC, etc.)</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/lo.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="ltree.html" title="F.23. ltree  --  type de données hiérarchique style arbre">F.23. ltree  --  type de données hiérarchique style arbre <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/lo.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/lo.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
