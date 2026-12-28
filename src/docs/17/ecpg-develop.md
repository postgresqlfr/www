---
title: "34.17. Fonctionnement Interne"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="ecpg.html"><span class="application">ECPG</span>  --  <acronym class="acronym">SQL</acronym> embarqué en C</a></span> » <span class="breadcrumb-node">Fonctionnement Interne</span><div class="supported-versions">Supported Versions: <a href="../18/ecpg-develop.html">18</a> / <strong>17</strong> / <a href="../16/ecpg-develop.html">16</a> / <a href="../15/ecpg-develop.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="ecpg-oracle-compat.html" title="34.16. Mode de compatibilité Oracle"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 34.16. Mode de compatibilité Oracle</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="ecpg.html" title="Chapitre 34. ECPG  --  SQL embarqué en C"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/ecpg-develop.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="information-schema.html" title="Chapitre 35. Schéma d&#x27;information">Chapitre 35. Schéma d&#x27;information <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 34\.17\. Fonctionnement Interne { id="ECPG-DEVELOP" }

<div class="pgContent"><p>
  Cette section explique comment <span class="application">ECPG</span>
  fonctionne en interne. Cette information peut être utile pour
  comprendre comment utiliser <span class="application">ECPG</span>.
 </p><p>
  Les quatre premières lignes écrites sur la sortie par
  <code class="command">ecpg</code> sont des lignes fixes. Deux sont des
  commentaires et deux sont des lignes d'inclusion nécessaires pour
  s'interfacer avec la librairie. Puis le préprocesseur lit le fichier
  et écrit la sortie. La plupart du temps, il répète simplement
  tout dans la sortie.
 </p><p>
  Quand il voit un ordre <code class="command">EXEC SQL</code>, il intervient
  et le modifie. La commande débute par <code class="command">EXEC SQL</code>
  et se termine par <code class="command">;</code>. Tout ce qui se trouve entre
  deux est traité comme un ordre <acronym class="acronym">SQL</acronym> et analysé
  pour substitution de variables.
 </p><p>
  Une substitution de variable se produit quand un symbole commence
  par un deux-points (<code class="literal">:</code>). La variable dont c'est le
  nom est recherchée parmi les variables qui ont été précédemment
  déclarées dans une section <code class="literal">EXEC SQL DECLARE</code>.
 </p><p>
  La fonction la plus importante de la librairie est
  <code class="function">ECPGdo</code>, qui s'occupe de l'exécution de la
  plupart des commandes. Elle prend un nombre variable d'arguments. Le
  nombre de ces arguments peut rapidement dépasser la cinquantaine, et
  nous espérons que cela ne posera de problème sur aucune plateforme.
 </p><p>
  Les arguments sont:

  </p><div class="variablelist"><dl class="variablelist"><dt id="ECPG-DEVELOP-LINE-NUMBER"><span class="term">Un numéro de ligne</span> <a href="#ECPG-DEVELOP-LINE-NUMBER" class="id_link">#</a></dt><dd><p>
      C'est le numéro de la ligne originale; c'est utilisé uniquement pour les messages d'erreu.
     </p></dd><dt id="ECPG-DEVELOP-STRING"><span class="term">Une chaîne</span> <a href="#ECPG-DEVELOP-STRING" class="id_link">#</a></dt><dd><p>
      C'est la commande <acronym class="acronym">SQL</acronym> à exécuter. Elle est
      modifiée par les variables d'entrée, c'est à dire les variables
      qui n'étaient pas connues au moment de la compilation mais qui
      doivent tout de même faire partie de la commande. Aux endroits
      où ces variables doivent être positionnées, la chaîne contient
      des <code class="literal">?</code>.
     </p></dd><dt id="ECPG-DEVELOP-INPUT-VARIABLES"><span class="term">Variables d'Entrée</span> <a href="#ECPG-DEVELOP-INPUT-VARIABLES" class="id_link">#</a></dt><dd><p>
      Chaque variable d'entrée entraîne la création de dix
      arguments. (Voir plus bas.)
     </p></dd><dt id="ECPG-DEVELOP-ECPGT-EOIT"><span class="term"><em class="parameter"><code>ECPGt_EOIT</code></em></span> <a href="#ECPG-DEVELOP-ECPGT-EOIT" class="id_link">#</a></dt><dd><p>
      Un <code class="type">enum</code> annonçant qu'il n'y a pas de variable
      d'entrées supplémentaires.
     </p></dd><dt id="ECPG-DEVELOP-OUTPUT-VARIABLES"><span class="term">Variables de Sortie</span> <a href="#ECPG-DEVELOP-OUTPUT-VARIABLES" class="id_link">#</a></dt><dd><p>
      Chaque variable de sortie entraîne la création de dix
      arguments. (Voir plus bas.) Ces variables sont renseignées par
      la fonction.
     </p></dd><dt id="ECPG-DEVELOP-ECPGT-EORT"><span class="term"><em class="parameter"><code>ECPGt_EORT</code></em></span> <a href="#ECPG-DEVELOP-ECPGT-EORT" class="id_link">#</a></dt><dd><p>
      Un <code class="type">enum</code> annonçant qu'il n'y a plus de variables.
     </p></dd></dl></div><p>
 </p><p>
  Pour chaque variable qui fait partie d'une commande
  <acronym class="acronym">SQL</acronym>, la fonction reçoit dix arguments:

  </p><div class="orderedlist"><ol class="orderedlist" type="1"><li class="listitem"><p>
     Le type sous forme de symbole spécial.
    </p></li><li class="listitem"><p>
     Un pointeur vers la valeur ou un pointeur vers le pointeur.
    </p></li><li class="listitem"><p>
     La taille de la variable si elle est <code class="type">char</code> ou <code class="type">varchar</code>.
    </p></li><li class="listitem"><p>
     Le nombre d'éléments du tableau (pour les fetch sur tableau).
    </p></li><li class="listitem"><p>
     Le décalage vers le prochain élément du tableau (pour les fetch sur tableau).
    </p></li><li class="listitem"><p>
     Le type de la variable indicateur sous forme de symbole special.
    </p></li><li class="listitem"><p>
     Un pointeur vers la variable indicateur.
    </p></li><li class="listitem"><p>
     0
    </p></li><li class="listitem"><p>
     Le nombre d'éléments du tableau d'indicateurs (pour les fetch sur tableau).
    </p></li><li class="listitem"><p>
     Le décalage vers le prochain élément du tableau d'indicateurs (pour
     les fetch sur tableau).
    </p></li></ol></div><p>
 </p><p>
  Notez que toutes les commandes SQL ne sont pas traitées de cette
  façon. Par exemple, un ordre d'ouverture de curseur comme:
  </p><pre class="programlisting">
EXEC SQL OPEN <em class="replaceable"><code>cursor</code></em>;
  </pre><p>
  n'est pas copié vers la sortie. À la place, la commande de curseur
  <code class="command">DECLARE</code> est utilisée à l'endroit de la commande
  <code class="command">OPEN</code> parce qu'elle ouvre effectivement le curseur.
 </p><p>
  Voici un exemple complet expliquant la sortie du préprocesseur sur
  un fichier <code class="filename">foo.pgc</code> (quelques détails pourraient
  changer en fonction de la version exacte du préprocesseur):
  </p><pre class="programlisting">
EXEC SQL BEGIN DECLARE SECTION;
int index;
int result;
EXEC SQL END DECLARE SECTION;
...
EXEC SQL SELECT res INTO :result FROM mytable WHERE index = :index;
  </pre><p>
  est traduit en :
  </p></div>

```sql
/* Processed by ecpg (2.6.0) */
/* These two include files are added by the preprocessor */
#include <ecpgtype.h>;
#include <ecpglib.h>;

/* exec sql begin declare section */

#line 1 "foo.pgc"

 int index;
 int result;
/* exec sql end declare section */
...
ECPGdo(__LINE__, NULL, "SELECT res FROM mytable WHERE index = ?     ",
        ECPGt_int,&(index),1L,1L,sizeof(int),
        ECPGt_NO_INDICATOR, NULL , 0L, 0L, 0L, ECPGt_EOIT,
        ECPGt_int,&(result),1L,1L,sizeof(int),
        ECPGt_NO_INDICATOR, NULL , 0L, 0L, 0L, ECPGt_EORT);
#line 147 "foo.pgc"

  
```

<div class="pgContent"><p>
  (L'indentation est ajoutée ici pour améliorer la lisibilité et
  n'est pas quelque chose que le préprocesseur effectue).
 </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="ecpg-oracle-compat.html" title="34.16. Mode de compatibilité Oracle"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 34.16. Mode de compatibilité Oracle</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="ecpg.html" title="Chapitre 34. ECPG  --  SQL embarqué en C"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/ecpg-develop.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="information-schema.html" title="Chapitre 35. Schéma d&#x27;information">Chapitre 35. Schéma d&#x27;information <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/ecpg-develop.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ecpg.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
