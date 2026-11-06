// This file is auto-generated, don't edit it. Thanks.

using System;
using System.Collections.Generic;
using System.IO;

using Tea;

namespace AlibabaCloud.SDK.Dingtalkminutes_1_0.Models
{
    public class OpenQueryMinutesSummaryResponseBody : TeaModel {
        [NameInMap("currentTemplate")]
        [Validation(Required=false)]
        public OpenQueryMinutesSummaryResponseBodyCurrentTemplate CurrentTemplate { get; set; }
        public class OpenQueryMinutesSummaryResponseBodyCurrentTemplate : TeaModel {
            [NameInMap("summaryTemplateId")]
            [Validation(Required=false)]
            public string SummaryTemplateId { get; set; }

            [NameInMap("summaryTemplateType")]
            [Validation(Required=false)]
            public string SummaryTemplateType { get; set; }

        }

        [NameInMap("fullSummary")]
        [Validation(Required=false)]
        public string FullSummary { get; set; }

        [NameInMap("generatingStatus")]
        [Validation(Required=false)]
        public string GeneratingStatus { get; set; }

        [NameInMap("textGenerationInfo")]
        [Validation(Required=false)]
        public OpenQueryMinutesSummaryResponseBodyTextGenerationInfo TextGenerationInfo { get; set; }
        public class OpenQueryMinutesSummaryResponseBodyTextGenerationInfo : TeaModel {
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

        [NameInMap("visualGenerationInfo")]
        [Validation(Required=false)]
        public OpenQueryMinutesSummaryResponseBodyVisualGenerationInfo VisualGenerationInfo { get; set; }
        public class OpenQueryMinutesSummaryResponseBodyVisualGenerationInfo : TeaModel {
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
