// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkcontract_1_0.models;

import com.aliyun.tea.*;

public class QueryTemplatesResponseBody extends TeaModel {
    @NameInMap("result")
    public QueryTemplatesResponseBodyResult result;

    @NameInMap("success")
    public Boolean success;

    public static QueryTemplatesResponseBody build(java.util.Map<String, ?> map) throws Exception {
        QueryTemplatesResponseBody self = new QueryTemplatesResponseBody();
        return TeaModel.build(map, self);
    }

    public QueryTemplatesResponseBody setResult(QueryTemplatesResponseBodyResult result) {
        this.result = result;
        return this;
    }
    public QueryTemplatesResponseBodyResult getResult() {
        return this.result;
    }

    public QueryTemplatesResponseBody setSuccess(Boolean success) {
        this.success = success;
        return this;
    }
    public Boolean getSuccess() {
        return this.success;
    }

    public static class QueryTemplatesResponseBodyResultDataList extends TeaModel {
        /**
         * <p>模板所属主体 ID。</p>
         */
        @NameInMap("companyId")
        public String companyId;

        /**
         * <p>模板所属主体名称。</p>
         */
        @NameInMap("companyName")
        public String companyName;

        /**
         * <p>专属外部数据源类型，无时为空。</p>
         */
        @NameInMap("externalDataSourceType")
        public String externalDataSourceType;

        /**
         * <p>实际文件来源类型。</p>
         */
        @NameInMap("fileSourceType")
        public String fileSourceType;

        /**
         * <p>模板 ID。</p>
         */
        @NameInMap("templateId")
        public String templateId;

        /**
         * <p>模板名称。</p>
         */
        @NameInMap("templateName")
        public String templateName;

        /**
         * <p>模板实际状态。</p>
         */
        @NameInMap("templateStatus")
        public String templateStatus;

        /**
         * <p>当前发布版本 ID，无发布版本时为空。</p>
         */
        @NameInMap("versionId")
        public String versionId;

        public static QueryTemplatesResponseBodyResultDataList build(java.util.Map<String, ?> map) throws Exception {
            QueryTemplatesResponseBodyResultDataList self = new QueryTemplatesResponseBodyResultDataList();
            return TeaModel.build(map, self);
        }

        public QueryTemplatesResponseBodyResultDataList setCompanyId(String companyId) {
            this.companyId = companyId;
            return this;
        }
        public String getCompanyId() {
            return this.companyId;
        }

        public QueryTemplatesResponseBodyResultDataList setCompanyName(String companyName) {
            this.companyName = companyName;
            return this;
        }
        public String getCompanyName() {
            return this.companyName;
        }

        public QueryTemplatesResponseBodyResultDataList setExternalDataSourceType(String externalDataSourceType) {
            this.externalDataSourceType = externalDataSourceType;
            return this;
        }
        public String getExternalDataSourceType() {
            return this.externalDataSourceType;
        }

        public QueryTemplatesResponseBodyResultDataList setFileSourceType(String fileSourceType) {
            this.fileSourceType = fileSourceType;
            return this;
        }
        public String getFileSourceType() {
            return this.fileSourceType;
        }

        public QueryTemplatesResponseBodyResultDataList setTemplateId(String templateId) {
            this.templateId = templateId;
            return this;
        }
        public String getTemplateId() {
            return this.templateId;
        }

        public QueryTemplatesResponseBodyResultDataList setTemplateName(String templateName) {
            this.templateName = templateName;
            return this;
        }
        public String getTemplateName() {
            return this.templateName;
        }

        public QueryTemplatesResponseBodyResultDataList setTemplateStatus(String templateStatus) {
            this.templateStatus = templateStatus;
            return this;
        }
        public String getTemplateStatus() {
            return this.templateStatus;
        }

        public QueryTemplatesResponseBodyResultDataList setVersionId(String versionId) {
            this.versionId = versionId;
            return this;
        }
        public String getVersionId() {
            return this.versionId;
        }

    }

    public static class QueryTemplatesResponseBodyResultData extends TeaModel {
        /**
         * <p>模板列表。</p>
         */
        @NameInMap("list")
        public java.util.List<QueryTemplatesResponseBodyResultDataList> list;

        /**
         * <p>当前页码。</p>
         */
        @NameInMap("pageNumber")
        public Integer pageNumber;

        /**
         * <p>每页数量。</p>
         */
        @NameInMap("pageSize")
        public Integer pageSize;

        /**
         * <p>满足查询条件的总数。</p>
         */
        @NameInMap("total")
        public Long total;

        public static QueryTemplatesResponseBodyResultData build(java.util.Map<String, ?> map) throws Exception {
            QueryTemplatesResponseBodyResultData self = new QueryTemplatesResponseBodyResultData();
            return TeaModel.build(map, self);
        }

        public QueryTemplatesResponseBodyResultData setList(java.util.List<QueryTemplatesResponseBodyResultDataList> list) {
            this.list = list;
            return this;
        }
        public java.util.List<QueryTemplatesResponseBodyResultDataList> getList() {
            return this.list;
        }

        public QueryTemplatesResponseBodyResultData setPageNumber(Integer pageNumber) {
            this.pageNumber = pageNumber;
            return this;
        }
        public Integer getPageNumber() {
            return this.pageNumber;
        }

        public QueryTemplatesResponseBodyResultData setPageSize(Integer pageSize) {
            this.pageSize = pageSize;
            return this;
        }
        public Integer getPageSize() {
            return this.pageSize;
        }

        public QueryTemplatesResponseBodyResultData setTotal(Long total) {
            this.total = total;
            return this;
        }
        public Long getTotal() {
            return this.total;
        }

    }

    public static class QueryTemplatesResponseBodyResult extends TeaModel {
        @NameInMap("data")
        public QueryTemplatesResponseBodyResultData data;

        @NameInMap("requestId")
        public String requestId;

        public static QueryTemplatesResponseBodyResult build(java.util.Map<String, ?> map) throws Exception {
            QueryTemplatesResponseBodyResult self = new QueryTemplatesResponseBodyResult();
            return TeaModel.build(map, self);
        }

        public QueryTemplatesResponseBodyResult setData(QueryTemplatesResponseBodyResultData data) {
            this.data = data;
            return this;
        }
        public QueryTemplatesResponseBodyResultData getData() {
            return this.data;
        }

        public QueryTemplatesResponseBodyResult setRequestId(String requestId) {
            this.requestId = requestId;
            return this;
        }
        public String getRequestId() {
            return this.requestId;
        }

    }

}
