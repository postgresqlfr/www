---
title: "SPI_execute_plan_extended"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi.html">Interface de programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi-interface.html">Fonctions d'interface</a></span> » <span class="breadcrumb-node">SPI_execute_plan_extended</span><div class="supported-versions">Supported Versions: <a href="../18/spi-spi-execute-plan-extended.html">18</a> / <a href="../17/spi-spi-execute-plan-extended.html">17</a> / <a href="../16/spi-spi-execute-plan-extended.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="spi-spi-execute-plan.html" title="SPI_execute_plan"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> SPI_execute_plan</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="spi-interface.html" title="47.1. Fonctions d&#x27;interface"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/spi-spi-execute-plan-extended.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="spi-spi-execute-plan-with-paramlist.html" title="SPI_execute_plan_with_paramlist">SPI_execute_plan_with_paramlist <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SPI-SPI-EXECUTE-PLAN-EXTENDED"></a><div class="titlepage"></div><a id="id-1.8.12.8.16.1" class="indexterm"></a></div>

## <span class="refentrytitle">SPI\_execute\_plan\_extended</span>

<div class="pgContent"><p>SPI_execute_plan_extended — exécute une requête préparée par <code class="function">SPI_prepare</code></p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
int SPI_execute_plan_extended(SPIPlanPtr <em class="parameter"><code>plan</code></em>,
                              const SPIExecuteOptions * <em class="parameter"><code>options</code></em>)
</pre></div>

## Description { id="id-1.8.12.8.16.5" }

<div class="pgContent"><p>
   <code class="function">SPI_execute_plan_extended</code> exécute une requête
   préparée par <code class="function">SPI_prepare</code> ou une similaire.
   La fonction est l'équivalent de <code class="function">SPI_execute_plan</code>,
   à l'exception que l'information sur les valeurs des paramètres passées à
   la requête est présentée différemment, et des options supplémentaires
   de contrôle d'exécution peuvent être fournies.
  </p><p>
   Les valeurs des paramètres de requêtes sont représentées par
   une structure <code class="literal">ParamListInfo</code>, ce qui est pratique pour
   fournir les valeurs qui sont déjà disponibles dans ce format. Des ensembles
   de paramètres dynamiques peuvent aussi être utilisées, à travers des fonctions
   d'accrochage spécifiées dans <code class="literal">ParamListInfo</code>.
  </p><p>
   De plus, au lieu de toujours accumuler les lignes de résultats dans une structure
   <code class="varname">SPI_tuptable</code>, les lignes peuvent être passées à un
   objet <code class="literal">DestReceiver</code> fourni par l'appelant au fur et à
   mesure de leur génération par l'exécuteur de requête. Ceci est particulièrement
   utile pour les requêtes qui peuvent générer de nombreuses lignes, comme les données
   peuvent être traitées au fur et à mesure au lieu d'être accumulées en mémoire.
  </p></div>

## Arguments { id="id-1.8.12.8.16.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">SPIPlanPtr <em class="parameter"><code>plan</code></em></code></span></dt><dd><p>
      Expression préparée (retournée par <code class="function">SPI_prepare</code>)
     </p></dd><dt><span class="term"><code class="literal">const SPIExecuteOptions * <em class="parameter"><code>options</code></em></code></span></dt><dd><p>
      Structure contenant les arguments optionnels
     </p></dd></dl></div><p>
   Les appelants doivent toujours mettre l'entièreté de la structure
   <em class="parameter"><code>options</code></em> à zéro, puis remplir les champs nécessaires
   à affecter. Ceci assure une compatibilité ascendante du code, car tous les
   champs qui seront ajoutés à la structure dans le futur seront
   rétro-compatibles s'ils sont mis à zéro. Les champs de
   <em class="parameter"><code>options</code></em> actuellement disponbiles sont :
  </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">ParamListInfo <em class="parameter"><code>params</code></em></code></span></dt><dd><p>
      Structure de données contenant les types et valeurs des paramètres de
      requêtes ; NULL si aucun
     </p></dd><dt><span class="term"><code class="literal">bool <em class="parameter"><code>read_only</code></em></code></span></dt><dd><p><code class="literal">true</code> pour les exécutions en lecture seule</p></dd><dt><span class="term"><code class="literal">bool <em class="parameter"><code>no_snapshots</code></em></code></span></dt><dd><p>
      <code class="literal">true</code> autorise l'exécution non atomique des instructions
      CALL et DO (mais ce champ est ignoré jusqu'à ce que le
      drapeau <code class="symbol">SPI_OPT_NONATOMIC</code> soit passé à
      <code class="function">SPI_connect_ext</code>)
     </p></dd><dt><span class="term"><code class="literal">bool <em class="parameter"><code>must_return_tuples</code></em></code></span></dt><dd><p>
      si <code class="literal">true</code>, lève une erreur si la requête n'est pas d'un
      type qui renvoie des lignes (ceci n'interdit pas le cas où elle
      pourrait renvoyer zéro ligne)
     </p></dd><dt><span class="term"><code class="literal">uint64 <em class="parameter"><code>tcount</code></em></code></span></dt><dd><p>
      Nombre maximal de lignes à retourner ou <code class="literal">0</code> pour illimité
     </p></dd><dt><span class="term"><code class="literal">DestReceiver * <em class="parameter"><code>dest</code></em></code></span></dt><dd><p>
      L'objet <code class="literal">DestReceiver</code> qui va recevoir toutes les
      lignes émises par la requête ; si NULL, les lignes des résultats
      sont accumulées dans une structure <code class="varname">SPI_tuptable</code>,
      comme dans <code class="function">SPI_execute_plan</code>
     </p></dd><dt><span class="term"><code class="literal">ResourceOwner <em class="parameter"><code>owner</code></em></code></span></dt><dd><p>
      Le propriétaire de ressources qui va garder un compteur de référence sur
      le plan pendant qu'il est exécuté. Si NULL, CurrentResourceOwner est
      utilisé. Ce champ est ignoré pour les plans non sauvegardés, comme SPI
      n'acquiert pas de compteur de référence dessus.
     </p></dd></dl></div></div>

## Valeur retournée { id="id-1.8.12.8.16.7" }

<div class="pgContent"><p>
   La valeur retournée est la même que pour <code class="function">SPI_execute_plan</code>.
  </p><p>
   Quand <em class="parameter"><code>options-&gt;dest</code></em> est NULL,
   <code class="varname">SPI_processed</code> et <code class="varname">SPI_tuptable</code> sont
   affectés comme dans <code class="function">SPI_execute_plan</code>. Quand
   <em class="parameter"><code>options-&gt;dest</code></em> n'est pas NULL,
   <code class="varname">SPI_processed</code> est mis à zéro et
   <code class="varname">SPI_tuptable</code> est mis à NULL.  Si un comptage de lignes
   est requis, l'appellant de l'objet <code class="literal">DestReceiver</code> doit
   s'en charger.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="spi-spi-execute-plan.html" title="SPI_execute_plan"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> SPI_execute_plan</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="spi-interface.html" title="47.1. Fonctions d&#x27;interface"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/spi-spi-execute-plan-extended.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="spi-spi-execute-plan-with-paramlist.html" title="SPI_execute_plan_with_paramlist">SPI_execute_plan_with_paramlist <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/spi-spi-execute-plan-extended.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/spi.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
