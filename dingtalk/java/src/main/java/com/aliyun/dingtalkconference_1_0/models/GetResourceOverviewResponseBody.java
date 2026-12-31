// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkconference_1_0.models;

import com.aliyun.tea.*;

public class GetResourceOverviewResponseBody extends TeaModel {
    @NameInMap("result")
    public java.util.List<GetResourceOverviewResponseBodyResult> result;

    public static GetResourceOverviewResponseBody build(java.util.Map<String, ?> map) throws Exception {
        GetResourceOverviewResponseBody self = new GetResourceOverviewResponseBody();
        return TeaModel.build(map, self);
    }

    public GetResourceOverviewResponseBody setResult(java.util.List<GetResourceOverviewResponseBodyResult> result) {
        this.result = result;
        return this;
    }
    public java.util.List<GetResourceOverviewResponseBodyResult> getResult() {
        return this.result;
    }

    public static class GetResourceOverviewResponseBodyResult extends TeaModel {
        @NameInMap("availableCount")
        public String availableCount;

        @NameInMap("bizType")
        public String bizType;

        @NameInMap("bizTypeName")
        public String bizTypeName;

        @NameInMap("business")
        public String business;

        @NameInMap("freeType")
        public String freeType;

        @NameInMap("name")
        public String name;

        @NameInMap("resourceType")
        public String resourceType;

        @NameInMap("totalCount")
        public String totalCount;

        @NameInMap("totalFragment")
        public String totalFragment;

        @NameInMap("updateType")
        public String updateType;

        @NameInMap("validCount")
        public String validCount;

        @NameInMap("validFragment")
        public String validFragment;

        public static GetResourceOverviewResponseBodyResult build(java.util.Map<String, ?> map) throws Exception {
            GetResourceOverviewResponseBodyResult self = new GetResourceOverviewResponseBodyResult();
            return TeaModel.build(map, self);
        }

        public GetResourceOverviewResponseBodyResult setAvailableCount(String availableCount) {
            this.availableCount = availableCount;
            return this;
        }
        public String getAvailableCount() {
            return this.availableCount;
        }

        public GetResourceOverviewResponseBodyResult setBizType(String bizType) {
            this.bizType = bizType;
            return this;
        }
        public String getBizType() {
            return this.bizType;
        }

        public GetResourceOverviewResponseBodyResult setBizTypeName(String bizTypeName) {
            this.bizTypeName = bizTypeName;
            return this;
        }
        public String getBizTypeName() {
            return this.bizTypeName;
        }

        public GetResourceOverviewResponseBodyResult setBusiness(String business) {
            this.business = business;
            return this;
        }
        public String getBusiness() {
            return this.business;
        }

        public GetResourceOverviewResponseBodyResult setFreeType(String freeType) {
            this.freeType = freeType;
            return this;
        }
        public String getFreeType() {
            return this.freeType;
        }

        public GetResourceOverviewResponseBodyResult setName(String name) {
            this.name = name;
            return this;
        }
        public String getName() {
            return this.name;
        }

        public GetResourceOverviewResponseBodyResult setResourceType(String resourceType) {
            this.resourceType = resourceType;
            return this;
        }
        public String getResourceType() {
            return this.resourceType;
        }

        public GetResourceOverviewResponseBodyResult setTotalCount(String totalCount) {
            this.totalCount = totalCount;
            return this;
        }
        public String getTotalCount() {
            return this.totalCount;
        }

        public GetResourceOverviewResponseBodyResult setTotalFragment(String totalFragment) {
            this.totalFragment = totalFragment;
            return this;
        }
        public String getTotalFragment() {
            return this.totalFragment;
        }

        public GetResourceOverviewResponseBodyResult setUpdateType(String updateType) {
            this.updateType = updateType;
            return this;
        }
        public String getUpdateType() {
            return this.updateType;
        }

        public GetResourceOverviewResponseBodyResult setValidCount(String validCount) {
            this.validCount = validCount;
            return this;
        }
        public String getValidCount() {
            return this.validCount;
        }

        public GetResourceOverviewResponseBodyResult setValidFragment(String validFragment) {
            this.validFragment = validFragment;
            return this;
        }
        public String getValidFragment() {
            return this.validFragment;
        }

    }

}
