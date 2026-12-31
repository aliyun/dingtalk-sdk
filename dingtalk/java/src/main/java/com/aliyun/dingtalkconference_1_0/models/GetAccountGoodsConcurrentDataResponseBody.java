// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkconference_1_0.models;

import com.aliyun.tea.*;

public class GetAccountGoodsConcurrentDataResponseBody extends TeaModel {
    @NameInMap("result")
    public java.util.List<GetAccountGoodsConcurrentDataResponseBodyResult> result;

    public static GetAccountGoodsConcurrentDataResponseBody build(java.util.Map<String, ?> map) throws Exception {
        GetAccountGoodsConcurrentDataResponseBody self = new GetAccountGoodsConcurrentDataResponseBody();
        return TeaModel.build(map, self);
    }

    public GetAccountGoodsConcurrentDataResponseBody setResult(java.util.List<GetAccountGoodsConcurrentDataResponseBodyResult> result) {
        this.result = result;
        return this;
    }
    public java.util.List<GetAccountGoodsConcurrentDataResponseBodyResult> getResult() {
        return this.result;
    }

    public static class GetAccountGoodsConcurrentDataResponseBodyResult extends TeaModel {
        @NameInMap("confTime")
        public String confTime;

        @NameInMap("maxCount")
        public String maxCount;

        @NameInMap("statDate")
        public String statDate;

        @NameInMap("statTag")
        public String statTag;

        @NameInMap("statType")
        public String statType;

        public static GetAccountGoodsConcurrentDataResponseBodyResult build(java.util.Map<String, ?> map) throws Exception {
            GetAccountGoodsConcurrentDataResponseBodyResult self = new GetAccountGoodsConcurrentDataResponseBodyResult();
            return TeaModel.build(map, self);
        }

        public GetAccountGoodsConcurrentDataResponseBodyResult setConfTime(String confTime) {
            this.confTime = confTime;
            return this;
        }
        public String getConfTime() {
            return this.confTime;
        }

        public GetAccountGoodsConcurrentDataResponseBodyResult setMaxCount(String maxCount) {
            this.maxCount = maxCount;
            return this;
        }
        public String getMaxCount() {
            return this.maxCount;
        }

        public GetAccountGoodsConcurrentDataResponseBodyResult setStatDate(String statDate) {
            this.statDate = statDate;
            return this;
        }
        public String getStatDate() {
            return this.statDate;
        }

        public GetAccountGoodsConcurrentDataResponseBodyResult setStatTag(String statTag) {
            this.statTag = statTag;
            return this;
        }
        public String getStatTag() {
            return this.statTag;
        }

        public GetAccountGoodsConcurrentDataResponseBodyResult setStatType(String statType) {
            this.statType = statType;
            return this;
        }
        public String getStatType() {
            return this.statType;
        }

    }

}
