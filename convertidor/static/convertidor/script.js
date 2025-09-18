// static/convertidor/script.js
(function($){
    $(function(){

    // formatea cada opción con la bandera (usa data-flag en <option>)
    function formatCurrency(state){
        if (!state.id) return state.text; // placeholder
        var $el = $(state.element);
        var flag = $el.data('flag') || '';
        // construye el HTML para mostrar (bandera + texto)
        var $wrap = $('<span>');
        if (flag) {
            // usando flag-icons (clase fi-xx) si la incluiste
            $wrap.append('<span class="fi fi-' + flag + '" style="margin-right:8px;"></span>');
        }
        $wrap.append(document.createTextNode(state.text));
        return $wrap;
    }

    // Inicializa select2 (aplica a ambos selects)
    $('#from, #to').select2({
        templateResult: formatCurrency,
        templateSelection: formatCurrency,
        width: '100%',
        minimumResultsForSearch: 0, // muestra el buscador siempre si hay muchas opciones
        dropdownCssClass: 'select2-dark' // clase para personalizar dropdown
    });

    // Si quieres mostrar una mini-bandera (img) al lado del select:
    function updateSmallFlag(selectId, imgSelector) {
        var $sel = $(selectId);
        var code = $sel.find(':selected').data('flag') || '';
        if (code) {
            $(imgSelector).attr('src', 'https://cdn.jsdelivr.net/npm/flag-icons/flags/4x3/' + code + '.svg').show();
        } else {
            $(imgSelector).hide();
        }
    }

    // Ejecuta al cargar y en cambios
    updateSmallFlag('#from', '#flag-from');
    updateSmallFlag('#to', '#flag-to');

    $('#from').on('change', function(){ updateSmallFlag('#from', '#flag-from'); });
    $('#to').on('change', function(){ updateSmallFlag('#to', '#flag-to'); });

    });
})(jQuery);
