---
title: "43.2. Structure de PL/pgSQL"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="plpgsql.html"><span class="application">PL/pgSQL</span>  --  Langage de procédures <acronym class="acronym">SQL</acronym></a></span> » <span class="breadcrumb-node">Structure de <span class="application">PL/pgSQL</span></span><div class="supported-versions">Supported Versions: <a href="../18/plpgsql-structure.html">18</a> / <a href="../17/plpgsql-structure.html">17</a> / <a href="../16/plpgsql-structure.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="plpgsql-overview.html" title="43.1. Aperçu"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 43.1. Aperçu</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="plpgsql.html" title="Chapitre 43. PL/pgSQL  --  Langage de procédures SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/plpgsql-structure.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="plpgsql-declarations.html" title="43.3. Déclarations">43.3. Déclarations <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 43\.2\. Structure de <span class="application">PL/pgSQL</span> { id="PLPGSQL-STRUCTURE" }

<div class="pgContent"><p>
   Les fonctions écrites en <span class="application">PL/pgSQL</span> sont définies
   auprès du serveur en exécutant les commandes <a class="xref" href="sql-createfunction.html" title="CREATE FUNCTION"><span class="refentrytitle">CREATE FUNCTION</span></a>. Une telle commande pourrait ressembler à
   ceci :
   </p></div>

```sql
CREATE FUNCTION une_fonction(integer, text) RETURNS integer
AS 'texte du corps de la fonction'
LANGUAGE plpgsql;
   
```

<div class="pgContent"><p>
   Le corps de la fonction est une simple chaîne littérale pour ce qui
   concerne <code class="command">CREATE FUNCTION</code>. Il est souvent utile
   d'utiliser les guillemets dollars (voir <a class="xref" href="sql-syntax-lexical.html#SQL-SYNTAX-DOLLAR-QUOTING" title="4.1.2.4. Constantes de chaînes avec guillemet dollar">Section 4.1.2.4</a>) pour écrire le corps de la fonction,
   plutôt que la syntaxe normale à base de guillemets simples. Sans les
   guillemets dollar, tout guillemet simple et antislashs dans le corps de
   la fonction doit être échappé en les doublant. Pratiquement tous les
   exemples de ce chapitre utilisent les littéraux en guillemets dollars dans
   les corps des fonctions.
  </p><p>
   <span class="application">PL/pgSQL</span> est un langage structuré en blocs.
   Le texte complet du corps d'une fonction doit être un
   <em class="firstterm">bloc</em>. Un bloc est défini comme :

   </p><pre class="synopsis">[<span class="optional"> &lt;&lt;<em class="replaceable"><code>label</code></em>&gt;&gt; </span>]
[<span class="optional"> DECLARE
    <em class="replaceable"><code>déclarations</code></em> </span>]
BEGIN
    <em class="replaceable"><code>instructions</code></em>
END [<span class="optional"> <em class="replaceable"><code>label</code></em> </span>];
   </pre><p>
  </p><p>
   Chaque déclaration et chaque expression au sein du bloc est terminé par un
   point-virgule. Un bloc qui apparaît à l'intérieur d'un autre bloc doit avoir
   un point-virgule après <code class="literal">END</code> (voir l'exemple ci-dessus) ;
   néanmoins, le <code class="literal">END</code> final qui conclut le corps d'une fonction
   n'a pas besoin de point-virgule.
  </p><div class="tip"><h3 class="title">Astuce</h3><p>
    Une erreur habituelle est d'écrire un point-virgule immédiatement
    après <code class="literal">BEGIN</code>. C'est incorrect et a comme résultat
    une erreur de syntaxe.
   </p></div><p>
   Un <em class="replaceable"><code>label</code></em> est seulement nécessaire si vous voulez
   identifier le bloc à utiliser dans une instruction <code class="literal">EXIT</code>
   ou pour qualifier les noms de variables déclarées dans le bloc. Si un label
   est écrit après <code class="literal">END</code>, il doit correspondre au label donné
   au début du bloc.
  </p><p>
   Tous les mots clés sont insensibles à la casse. Les identifiants sont
   convertis implicitement en minuscule sauf dans le cas de l'utilisation
   de guillemets doubles. Le comportement est donc identique à celui des
   commandes SQL habituelles.
  </p><p>
   Les commentaires fonctionnent de la même manière tant dans du
   <span class="application">PL/pgSQL</span> que dans le code SQL. Un double tiret
   (<code class="literal">--</code>) commence un commentaire et celui-ci continue jusqu'à
   la fin de la ligne. Un <code class="literal">/*</code> commence un bloc de
   commentaire qui continue jusqu'au <code class="literal">*/</code> correspondant. Les
   blocs de commentaires peuvent imbriquer les uns dans les autres.
  </p><p>
   Chaque expression de la section expression d'un bloc peut être un
   <em class="firstterm">sous-bloc</em>.  Les sous-blocs peuvent être utilisés pour
   des groupements logiques ou pour situer des variables locales dans un petit groupe
   d'instructions. Les variables déclarées dans un sous-bloc masquent toute
   variable nommée de façon similaire dans les blocs externes pendant toute la durée du
   sous-bloc. Cependant, vous pouvez accéder aux variables externes si vous
   qualifiez leur nom du label de leur bloc. Par exemple :
   </p></div>

```sql
CREATE FUNCTION une_fonction() RETURNS integer AS $$
<< blocexterne >>
DECLARE
    quantite integer := 30;
BEGIN
    RAISE NOTICE 'quantité vaut ici %', quantite;  -- affiche 30
    quantite := 50;
    --
    -- Crée un sous-bloc
    --
    DECLARE
        quantite integer := 80;
    BEGIN
        RAISE NOTICE 'quantite vaut ici %', quantite;  -- affiche 80
	RAISE NOTICE 'la quantité externe vaut ici %', blocexterne.quantite;  -- affiche 50
    END;

    RAISE NOTICE 'quantité vaut ici %', quantite;  -- affiche 50

    RETURN quantite;
END;
$$ LANGUAGE plpgsql;
   
```

<div class="pgContent"><p>
  </p><div class="note"><h3 class="title">Note</h3><p>
    Il existe un bloc externe caché entourant le corps de
    toute fonction <span class="application">PL/pgSQL</span>. Ce bloc fournit la
    déclaration des paramètres de la fonction ainsi que quelques variables
    spéciales comme <code class="literal">FOUND</code> (voir la
    <a class="xref" href="plpgsql-statements.html#PLPGSQL-STATEMENTS-DIAGNOSTICS" title="43.5.5. Obtention du statut du résultat">Section 43.5.5</a>). Le bloc externe a pour
    label le nom de la fonction. Cela a pour conséquence que les paramètres et les
    variables spéciales peuvent être qualifiés du nom de la fonction.
   </p></div><p>
   Il est important de ne pas confondre l'utilisation de
   <code class="command">BEGIN</code>/<code class="command">END</code> pour grouper les instructions dans
   <span class="application">PL/pgSQL</span> avec les commandes pour le
   contrôle des transactions. Les <code class="command">BEGIN</code>/<code class="command">END</code> de
   <span class="application">PL/pgSQL</span> ne servent qu'au groupement ; ils ne débutent
   ni ne terminent une transaction. Voir <a class="xref" href="plpgsql-transactions.html" title="43.8. Gestion des transactions">Section 43.8</a>
   pour plus d'informations sur la gestion des transactions dans
   <span class="application">PL/pgSQL</span>. De plus, un bloc contenant une clause
   <code class="literal">EXCEPTION</code> forme réellement une sous-transaction qui peut
   être annulée sans affecter la transaction externe. Pour plus d'informations
   sur ce point, voir la <a class="xref" href="plpgsql-control-structures.html#PLPGSQL-ERROR-TRAPPING" title="43.6.8. Récupérer les erreurs">Section 43.6.8</a>.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="plpgsql-overview.html" title="43.1. Aperçu"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 43.1. Aperçu</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="plpgsql.html" title="Chapitre 43. PL/pgSQL  --  Langage de procédures SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/plpgsql-structure.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="plpgsql-declarations.html" title="43.3. Déclarations">43.3. Déclarations <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/plpgsql-structure.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/plpgsql.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
