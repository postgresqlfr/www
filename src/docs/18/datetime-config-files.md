---
title: "B.4. Fichiers de configuration date/heure"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="datetime-appendix.html">Support de date/heure</a></span> » <span class="breadcrumb-node">Fichiers de configuration date/heure</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/datetime-config-files.html">17</a> / <a href="../16/datetime-config-files.html">16</a> / <a href="../15/datetime-config-files.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="datetime-keywords.html" title="B.3. Mots-clés Date/Heure"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> B.3. Mots-clés Date/Heure</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="datetime-appendix.html" title="Annexe B. Support de date/heure"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/datetime-config-files.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="datetime-posix-timezone-specs.html" title="B.5. Spécification POSIX des fuseaux horaires">B.5. Spécification POSIX des fuseaux horaires <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## B\.4\. Fichiers de configuration date/heure { id="DATETIME-CONFIG-FILES" }

<div class="pgContent"><a id="id-1.11.3.7.2" class="indexterm"></a><p>
   Comme il n'existe pas de réel standard des abréviations de fuseaux
   horaire, <span class="productname">PostgreSQL</span> permet de personnaliser
   l'ensemble des abréviations acceptées par le serveur en entrée.
   Voici deux sources poru ces abréviations :

   </p><div class="orderedlist"><ol class="orderedlist" type="1"><li class="listitem"><p>
      Le paramètre <a class="xref" href="runtime-config-client.html#GUC-TIMEZONE">TimeZone</a> est habituellement configuré
      au nom d'une entrée de la base de données IANA des fuseaux horaires. Si
      cette zone a des abréviations fréquemment utilisées, elles apparaitront
      dans les données IANA et <span class="productname">PostgreSQL</span> reconnaîtra
      de préférence ces abréviations avec la signification donnée dans les
      données IANA. Par exemple, si <code class="varname">timezone</code> est configuré à
      <code class="literal">America/New_York</code>, alors <code class="literal">EST</code> sera
      compris comme UTC-5 et <code class="literal">EDT</code> sera compris comme UTC-4.
      (Ces abréviations IANA seront aussi utilisées en sortie, si <a class="xref" href="runtime-config-client.html#GUC-DATESTYLE">DateStyle</a> est configuré en un style qui préfère les
      abréviations non numériques de zones.)
     </p></li><li class="listitem"><p>
      Si une abréviation n'est pas trouvée pour le fuseau horaire IANA utilisé,
      elle est cherchée dans la liste indiquée par le paramètre <a class="xref" href="runtime-config-client.html#GUC-TIMEZONE-ABBREVIATIONS">timezone_abbreviations</a>. La liste
      <code class="varname">timezone_abbreviations</code> est principalement utile pour
      autoriser les entrées datetime à reconnaître les abréviations pour les
      fuseaux horaires autre que la zone actuelle. (Ces abréviations ne seront
      pas utilisées en sortie.)
     </p></li></ol></div><p>
   </p><p>
   Bien que le paramètre <code class="varname">timezone_abbreviations</code> détermine
   l'ensemble des abréviations actives. Bien que tout utilisateur de la base
   puisse modifier ce paramètre, les valeurs possibles sont
   sous le contrôle de l'administrateur de bases de données  --  ce sont en fait
   les noms des fichiers de configuration stockés dans
   <code class="filename">.../share/timezonesets/</code> du répertoire d'installation.
   En ajoutant ou en modifiant les fichiers de ce répertoire, l'administrateur
   peut définir les règles d'abréviation des fuseaux horaires.
  </p><p>
   <code class="varname">timezone_abbreviations</code> peut prendre tout nom
   de fichier situé dans <code class="filename">.../share/timezonesets/</code>, sous
   réserve que ce nom soit purement alphabétique. (L'interdiction de
   caractères non alphabétique dans <code class="varname">timezone_abbreviations</code>
   empêche la lecture de fichiers en dehors du répertoire prévu et
   celle de fichiers de sauvegarde ou autre.)
  </p><p>
   Un fichier d'abréviation de zones horaires peut contenir des lignes blanches
   et des commentaires (commençant avec un <code class="literal">#</code>). Les
   autres lignes doivent suivre l'un des formats suivants :

   </p><pre class="synopsis">
<em class="replaceable"><code>abréviation_fuseau_horaire</code></em> <em class="replaceable"><code>décalage</code></em>
<em class="replaceable"><code>abréviation_fuseau_horaire</code></em> <em class="replaceable"><code>décalage</code></em> D
<em class="replaceable"><code>abréviation_fuseau_horaire</code></em> <em class="replaceable"><code>nom_fuseau_horaire</code></em>
@INCLUDE <em class="replaceable"><code>nom_fichier</code></em>
@OVERRIDE
   </pre><p>
  </p><p>
   Un <em class="replaceable"><code>abréviation_fuseau_horaire</code></em> n'est que
   l'abréviation définie. Le <em class="replaceable"><code>décalage</code></em> est un entier
   donnant le décalage en secondes à partir d'UTC, une valeur positive
   signifiant à l'est de Greenwich, une valeur négative à l'ouest. Ainsi,
   -18000 représente cinq heures à l'ouest de Greenwich, soit l'heure standard
   de la côte ouest nord américaine. <code class="literal">D</code> indique que le nom
   du fuseau représente une heure soumise à des règles de changement d'heure
   plutôt que l'heure standard.
  </p><p>
   Autrement, un <em class="replaceable"><code>nom_fuseau_horaire</code></em> peut être
   indiqué, référençant un nom de fuseau horaire défini dans la base de
   données IANA. La définition du fuseau est consultée pour voir si
   l'abréviation est ou était utilisée pour ce fuseau et, si c'est bien le
   cas, la signification appropriée est utilisée  --  la signification qui
   était utilisée pour l'horodatage dont la valeur était en cours de
   détermination ou la signification utilisée immédiatement avant ça si elle
   n'était pas actuelle à ce moment, ou la signification la plus ancienne si
   elle était utilisée seulement après ce moment. Ce comportement est
   essentiel pour gérer les abréviations dont la signification a varié dans
   l'histoire. Il est aussi permis de définir une abréviation en terme de nom
   de fuseau horaire pour lequel cette abréviation n'apparaît pas ; alors
   utiliser l'abréviation est équivalent à écrire le nom du fuseau horaire.
  </p><div class="tip"><h3 class="title">Astuce</h3><p>
    Utiliser un entier simple pour le <em class="replaceable"><code>décalage</code></em> est
    préféré lors de la définition d'une abréviation dont le décalage à partir
    d'UTC n'a jamais changé, car ce type d'abréviation est bien moins coûteuse
    à traiter que celles qui réclament de consulter la définition du fuseau
    horaire.
   </p></div><p>
   La syntaxe <code class="literal">@INCLUDE</code> autorise l'inclusion d'autres fichiers
   du répertoire <code class="filename">.../share/timezonesets/</code>. Les inclusions
   peuvent être imbriquées jusqu'à une certaine profondeur.
  </p><p>
   La syntaxe <code class="literal">@OVERRIDE</code> indique que les entrées suivantes
   du fichier peuvent surcharger les entrées précédentes (c'est-à-dire des
   entrées obtenues à partir de fichiers inclus). Sans cela, les définitions en
   conflit au sein d'une même abréviation lèvent une erreur.
  </p><p>
   Dans une installation non modifiée, le fichier <code class="filename">Default</code>
   contient toutes les abréviations de fuseaux horaire, sans conflit, pour la
   quasi-totalité du monde. Les fichiers supplémentaires <code class="filename">Australia</code>
   et <code class="filename">India</code> sont fournis pour ces régions : ces
   fichiers incluent le fichier <code class="literal">Default</code> puis
   ajoutent ou modifient les fuseaux horaires si nécessaire.
  </p><p>
   Pour des raisons de référence, une installation standard contient aussi
   des fichiers <code class="filename">Africa.txt</code>, <code class="filename">America.txt</code>,
   etc. qui contiennent des informations sur les abréviations connues et
   utilisées en accord avec la base de données de fuseaux horaires
   IANA. Les définitions des noms de zone trouvées dans ces
   fichiers peuvent être copiées et collées dans un fichier de configuration
   personnalisé si nécessaire. Il ne peut pas être fait directement référence
   à ces fichiers dans le paramètre
   <code class="varname">timezone_abbreviations</code> à cause du point dans leur nom.
  </p><div class="note"><h3 class="title">Note</h3><p>
    Si une erreur survient lors de la lecture des abréviations de
    fuseaux horaires, aucune nouvelle valeur n'est acceptée mais les anciennes
    sont conservées. Si l'erreur survient au démarrage de la base, celui-ci échoue.
   </p></div><div class="caution"><h3 class="title">Attention</h3><p>
    Les abréviations de fuseau horaire définies dans le fichier de configuration
    surchargent les informations sans fuseau définies nativement dans
    <span class="productname">PostgreSQL</span>.
    Par exemple, le fichier de configuration <code class="filename">Australia</code>
    définit <code class="literal">SAT</code> (<span class="foreignphrase"><em class="foreignphrase">South Australian Standard
     Time</em></span>, soit l'heure standard pour l'Australie du sud). Si
    ce fichier est actif, <code class="literal">SAT</code> n'est plus reconnu comme
    abréviation de samedi (<span class="foreignphrase"><em class="foreignphrase">Saturday</em></span>).
   </p></div><div class="caution"><h3 class="title">Attention</h3><p>
    Si les fichiers de <code class="filename">.../share/timezonesets/</code> sont
    modifiés, il revient à l'utilisateur de procéder à leur sauvegarde  -- 
    une sauvegarde normale de base n'inclut pas ce répertoire.
   </p></div><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="datetime-keywords.html" title="B.3. Mots-clés Date/Heure"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> B.3. Mots-clés Date/Heure</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="datetime-appendix.html" title="Annexe B. Support de date/heure"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/datetime-config-files.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="datetime-posix-timezone-specs.html" title="B.5. Spécification POSIX des fuseaux horaires">B.5. Spécification POSIX des fuseaux horaires <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/datetime-config-files.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/datetime.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
