// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkcontract_1_0.models;

import com.aliyun.tea.*;

public class QueryTemplatesRequest extends TeaModel {
    /**
     * <p>按模板主体 ID 筛选。</p>
     */
    @NameInMap("companyId")
    public String companyId;

    /**
     * <p>按模板主体名称精确筛选。</p>
     */
    @NameInMap("companyName")
    public String companyName;

    /**
     * <p>企业ID（非必填，未传时从系统参数 orgId 转换获取）</p>
     */
    @NameInMap("corpId")
    public String corpId;

    /**
     * <p>页码，默认 1。</p>
     */
    @NameInMap("pageNumber")
    public Integer pageNumber;

    /**
     * <p>每页数量，默认 20，范围 1 至 100。</p>
     */
    @NameInMap("pageSize")
    public Integer pageSize;

    /**
     * <p>请求ID（非必填，用于链路追踪。未传时由服务端自动生成）</p>
     */
    @NameInMap("requestId")
    public String requestId;

    /**
     * <p>可选，按该 OA 员工 userId 对应人员的模板可见范围筛选；不传时不按人员筛选。</p>
     */
    @NameInMap("userId")
    public String userId;

    public static QueryTemplatesRequest build(java.util.Map<String, ?> map) throws Exception {
        QueryTemplatesRequest self = new QueryTemplatesRequest();
        return TeaModel.build(map, self);
    }

    public QueryTemplatesRequest setCompanyId(String companyId) {
        this.companyId = companyId;
        return this;
    }
    public String getCompanyId() {
        return this.companyId;
    }

    public QueryTemplatesRequest setCompanyName(String companyName) {
        this.companyName = companyName;
        return this;
    }
    public String getCompanyName() {
        return this.companyName;
    }

    public QueryTemplatesRequest setCorpId(String corpId) {
        this.corpId = corpId;
        return this;
    }
    public String getCorpId() {
        return this.corpId;
    }

    public QueryTemplatesRequest setPageNumber(Integer pageNumber) {
        this.pageNumber = pageNumber;
        return this;
    }
    public Integer getPageNumber() {
        return this.pageNumber;
    }

    public QueryTemplatesRequest setPageSize(Integer pageSize) {
        this.pageSize = pageSize;
        return this;
    }
    public Integer getPageSize() {
        return this.pageSize;
    }

    public QueryTemplatesRequest setRequestId(String requestId) {
        this.requestId = requestId;
        return this;
    }
    public String getRequestId() {
        return this.requestId;
    }

    public QueryTemplatesRequest setUserId(String userId) {
        this.userId = userId;
        return this;
    }
    public String getUserId() {
        return this.userId;
    }

}
