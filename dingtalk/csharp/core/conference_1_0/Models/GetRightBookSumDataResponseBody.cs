// This file is auto-generated, don't edit it. Thanks.

using System;
using System.Collections.Generic;
using System.IO;

using Tea;

namespace AlibabaCloud.SDK.Dingtalkconference_1_0.Models
{
    public class GetRightBookSumDataResponseBody : TeaModel {
        [NameInMap("averageConcurrentUsed")]
        [Validation(Required=false)]
        public int? AverageConcurrentUsed { get; set; }

        [NameInMap("averageCount")]
        [Validation(Required=false)]
        public string AverageCount { get; set; }

        [NameInMap("averageDuration")]
        [Validation(Required=false)]
        public string AverageDuration { get; set; }

        [NameInMap("averageMeetingDuration")]
        [Validation(Required=false)]
        public int? AverageMeetingDuration { get; set; }

        [NameInMap("averagePerson")]
        [Validation(Required=false)]
        public string AveragePerson { get; set; }

        [NameInMap("maxConcurrentUsed")]
        [Validation(Required=false)]
        public int? MaxConcurrentUsed { get; set; }

        [NameInMap("sumConcurrentUsed")]
        [Validation(Required=false)]
        public int? SumConcurrentUsed { get; set; }

        [NameInMap("totalCount")]
        [Validation(Required=false)]
        public int? TotalCount { get; set; }

        [NameInMap("totalDuration")]
        [Validation(Required=false)]
        public int? TotalDuration { get; set; }

        [NameInMap("totalMeetingDuration")]
        [Validation(Required=false)]
        public int? TotalMeetingDuration { get; set; }

        [NameInMap("totalPerson")]
        [Validation(Required=false)]
        public int? TotalPerson { get; set; }

    }

}
