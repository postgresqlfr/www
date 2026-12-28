---
title: "F.46. unaccent -- un dictionnaire de recherche plein texte qui supprime les accents"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-node">unaccent  --  un dictionnaire de recherche plein texte qui supprime
  les accents</span><div class="supported-versions">Supported Versions: <a href="../18/unaccent.html">18</a> / <strong>17</strong> / <a href="../16/unaccent.html">16</a> / <a href="../15/unaccent.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="tsm-system-time.html" title="F.45. tsm_system_time  -- 
  méthode d&#x27;échantillonnage SYSTEM_TIME pour
  TABLESAMPLE"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> F.45. tsm_system_time  -- 
  méthode d&#x27;échantillonnage SYSTEM_TIME pour
  TABLESAMPLE</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/unaccent.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="uuid-ossp.html" title="F.47. uuid-ossp  --  un générateur d&#x27;UUID">F.47. uuid-ossp  --  un générateur d&#x27;UUID <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## F\.46\. unaccent \-\- un dictionnaire de recherche plein texte qui supprime les accents { id="UNACCENT" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="unaccent.html#UNACCENT-CONFIGURATION">F.46.1. Configuration</a></span></dt><dt><span class="sect2"><a href="unaccent.html#UNACCENT-USAGE">F.46.2. Utilisation</a></span></dt><dt><span class="sect2"><a href="unaccent.html#UNACCENT-FUNCTIONS">F.46.3. Fonctions</a></span></dt></dl></div><a id="id-1.11.7.57.2" class="indexterm"></a><p>
  <code class="filename">unaccent</code> est un dictionnaire de recherche plein texte
  qui supprime les
  accents d'un lexème. C'est un dictionnaire de filtre, ce qui signifie que sa
  sortie est passée au prochain dictionnaire (s'il y en a un), contrairement
  au comportement normal des dictionnaires. Cela permet le traitement des
  accents pour la recherche plein texte.
 </p><p>
  L'implémentation actuelle d'<code class="filename">unaccent</code> ne peut pas être
  utilisée comme un dictionnaire de normalisation pour un dictionnaire
  <code class="filename">thesaurus</code>.
 </p><p>
  Ce module est considéré comme <span class="quote">« <span class="quote">trusted</span> »</span>, ce qui signifie qu'il
  peut être installé par des utilisateurs simples (sans attribut
  <code class="literal">SUPERUSER</code>) et qui ont l'attribut
  <code class="literal">CREATE</code> sur la base de données courante.
 </p></div>

### F\.46\.1\. Configuration { id="UNACCENT-CONFIGURATION" }

<div class="pgContent"><p>
   Le dictionnaire <code class="literal">unaccent</code> accepte les options
   suivantes :
  </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
     <code class="literal">RULES</code> est le nom de base du fichier contenant la liste
     des règles de traduction. Ce fichier doit être stocké dans le répertoire
     <code class="filename">$SHAREDIR/tsearch_data/</code> (<code class="literal">$SHAREDIR</code>
     étant le répertoire des données partagées de
     <span class="productname">PostgreSQL</span>). Son nom doit se terminer avec
     l'extension <code class="literal">.rules</code> (qui ne doit pas être inclus dans
     le paramètre <code class="literal">RULES</code>).
    </p></li></ul></div><p>
   Le fichier des règles a le format suivant :
  </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
     Chaque ligne représente une règle de traduction, consistant en un
     caractère avec accent, suivi d'un caractère sans accent. Le premier est
     traduit avec le second. Par exemple :
     </p><pre class="programlisting">À        A
Á        A
Â         A
Ã        A
Ä          A
Å         A
Æ         AE</pre><p>
     Les deux caractères doivent être séparés par des espaces blancs, et tout
     espace blanc au début et à la fin d'une ligne est ignoré.
    </p></li><li class="listitem"><p>
     Sinon, si seulement un caractère est donné sur une ligne, les occurrences
     de ce caractère sont supprimées. Ceci est utile dans les langues où les
     accents sont représentés par des caractères séparés.
    </p></li><li class="listitem"><p>
     Actuellement, chaque caractère peut être une chaîne ne contenant pas
     d'espace blanc, pour que les dictionnaires <code class="filename">unaccent</code>
     puissent être utilisés pour d'autres types de substitutions de sous-
     chaînes au delà des suppressions de signes diacritiques.
    </p></li><li class="listitem"><p>
     Certains caractères, comme les symboles numériques, peuvent
     réclamer des espaces blancs dans leur règle de traduction. Il est
     possible d'utiliser des guillemets doubles autour des caractères
     traduits dans ce cas. Un guillemet double a besoin d'être échappé avec
     un deuxième guillemet double lorsqu'il faut en inclure un dans les
     caractères traduits. Par exemple :
</p><pre class="programlisting">
¼      " 1/4"
½      " 1/2"
¾      " 3/4"
“       """"
”       """"
</pre><p>
    </p></li><li class="listitem"><p>
     Comme avec d'autres fichiers de configuration de la recherche plein texte
     avec <span class="productname">PostgreSQL</span>, le fichier de règles doit
     être stocké dans l'encodage UTF-8. Les données sont automatiquement
     traduites dans l'encodage courant de la base de données lors du
     chargement. Toute ligne contenant des caractères non traduisibles est
     ignorée silencieusement, de façon à ce que les fichiers de règles
     puissent contenir des règles qui ne sont pas applicables dans l'encodage
     courant.
    </p></li></ul></div><p>
   Un exemple plus complet, qui est directement utile pour les langages
   européens, se trouve dans <code class="filename">unaccent.rules</code>, qui est
   installé dans le répertoire <code class="filename">$SHAREDIR/tsearch_data/</code>
   une fois le module <code class="filename">unaccent</code> installé. Ce fichier
   de règles traduit les caractères avec accent vers le même caractère
   sans accent. Il étend aussi les ligatures en une série équivalente de
   caractères simples (par exemple, Æ devient AE).
  </p></div>

### F\.46\.2\. Utilisation { id="UNACCENT-USAGE" }

<div class="pgContent"><p>
   Installer l'extension <code class="literal">unaccent</code> crée
   un modèle de recherche de texte appelé <code class="literal">unaccent</code> et un
   dictionnaire basé sur ce modèle, appelé lui-aussi
   <code class="literal">unaccent</code>. Le dictionnaire <code class="literal">unaccent</code> a
   le paramètre par défaut <code class="literal">RULES='unaccent'</code>, qui le rend
   directement utilisable avec le fichier standard
   <code class="filename">unaccent.rules</code>. Si vous le souhaitez, vous pouvez
   modifier le paramètre. Par exemple :

</p><pre class="programlisting">
ma_base=# ALTER TEXT SEARCH DICTIONARY unaccent (RULES='mes_regles');
     </pre><p>

     Vous pouvez aussi créer de nouveaux dictionnaires basés sur le modèle.
    </p><p>
     Pour tester le dictionnaire, vous pouvez essayer la requête suivante :

     </p><pre class="programlisting">
ma_base=# select ts_lexize('unaccent','Hôtel');
 ts_lexize
-----------
 {Hotel}
(1 row)
     </pre><p>
    </p><p>
     Voici un exemple montrant comment installer le dictionnaire
     <code class="filename">unaccent</code> dans une configuration de recherche plein
     texte :
     </p><pre class="programlisting">
ma_base=# CREATE TEXT SEARCH CONFIGURATION fr ( COPY = french );
ma_base=# ALTER TEXT SEARCH CONFIGURATION fr
        ALTER MAPPING FOR hword, hword_part, word
        WITH unaccent, french_stem;
ma_base=# select to_tsvector('fr','Hôtels de la Mer');
    to_tsvector
-------------------
 'hotel':1 'mer':4
(1 row)

ma_base=# select to_tsvector('fr','Hôtel de la Mer') @@ to_tsquery('fr','Hotels');
 ?column?
----------
 t
(1 row)
ma_base=# select ts_headline('fr','Hôtel de la Mer',to_tsquery('fr','Hotels'));
      ts_headline
------------------------
  &lt;b&gt;Hôtel&lt;/b&gt;de la Mer
(1 row)

     </pre><p>
    </p></div>

### F\.46\.3\. Fonctions { id="UNACCENT-FUNCTIONS" }

<div class="pgContent"><p>
     La fonction <code class="function">unaccent()</code> supprime les accents d'une
     chaîne de caractères donnée. Elle utilise un dictionnaire de type
     <code class="filename">unaccent</code> mais elle peut être utilisé en dehors du
     contexte normal de la recherche plein texte.
    </p><a id="id-1.11.7.57.8.3" class="indexterm"></a><pre class="synopsis">
unaccent([<span class="optional"><em class="replaceable"><code>dictionary</code></em> <code class="type">regdictionary</code>, </span>] <em class="replaceable"><code>string</code></em> <code class="type">text</code>) returns <code class="type">text</code>
    </pre><p>
     Si l'argument <em class="replaceable"><code>dictionary</code></em> est
     omis, le dictionnaire de recherche plein texte nommé
     <code class="literal">unaccent</code> et apparaissant dans le même schéma que la
     fonction <code class="function">unaccent()</code> elle-même est utilisé
    </p><p>
     </p></div>

```sql
SELECT unaccent('unaccent','Hôtel');
SELECT unaccent('Hôtel');
     
```

<div class="pgContent"><p>
    </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="tsm-system-time.html" title="F.45. tsm_system_time  -- 
  méthode d&#x27;échantillonnage SYSTEM_TIME pour
  TABLESAMPLE"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> F.45. tsm_system_time  -- 
  méthode d&#x27;échantillonnage SYSTEM_TIME pour
  TABLESAMPLE</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/unaccent.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="uuid-ossp.html" title="F.47. uuid-ossp  --  un générateur d&#x27;UUID">F.47. uuid-ossp  --  un générateur d&#x27;UUID <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/unaccent.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/unaccent.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
