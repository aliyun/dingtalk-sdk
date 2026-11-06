// This file is auto-generated, don't edit it. Thanks.

using System;
using System.Collections.Generic;
using System.IO;

using Tea;

namespace AlibabaCloud.SDK.Dingtalkminutes_1_0.Models
{
    public class QuerySummaryWithTemplateResponseBody : TeaModel {
        [NameInMap("generatingStatus")]
        [Validation(Required=false)]
        public string GeneratingStatus { get; set; }

        [NameInMap("summaryText")]
        [Validation(Required=false)]
        public string SummaryText { get; set; }

        [NameInMap("textGenerationInfo")]
        [Validation(Required=false)]
        public QuerySummaryWithTemplateResponseBodyTextGenerationInfo TextGenerationInfo { get; set; }
        public class QuerySummaryWithTemplateResponseBodyTextGenerationInfo : TeaModel {
            [NameInMap("reason")]
            [Validation(Required=false)]
            public string Reason { get; set; }

            [NameInMap("state")]
            [Validation(Required=false)]
            public string State { get; set; }

            [NameInMap("terminal")]
            [Validation(Required=false)]
            public bool? Terminal { get; set; }

        }

        [NameInMap("visualGeneratingStatus")]
        [Validation(Required=false)]
        public string VisualGeneratingStatus { get; set; }

        [NameInMap("visualGenerationInfo")]
        [Validation(Required=false)]
        public QuerySummaryWithTemplateResponseBodyVisualGenerationInfo VisualGenerationInfo { get; set; }
        public class QuerySummaryWithTemplateResponseBodyVisualGenerationInfo : TeaModel {
            [NameInMap("reason")]
            [Validation(Required=false)]
            public string Reason { get; set; }

            [NameInMap("state")]
            [Validation(Required=false)]
            public string State { get; set; }

            [NameInMap("terminal")]
            [Validation(Required=false)]
            public bool? Terminal { get; set; }

        }

    }

}
