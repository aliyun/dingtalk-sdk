// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkim_1_0.models;

import com.aliyun.tea.*;

public class ListOrgMessageOpenSceneGroupsArchiveDetailsRequest extends TeaModel {
    @NameInMap("maxResults")
    public Integer maxResults;

    @NameInMap("nextToken")
    public String nextToken;

    @NameInMap("startTime")
    public Long startTime;

    @NameInMap("templateId")
    public String templateId;

    public static ListOrgMessageOpenSceneGroupsArchiveDetailsRequest build(java.util.Map<String, ?> map) throws Exception {
        ListOrgMessageOpenSceneGroupsArchiveDetailsRequest self = new ListOrgMessageOpenSceneGroupsArchiveDetailsRequest();
        return TeaModel.build(map, self);
    }

    public ListOrgMessageOpenSceneGroupsArchiveDetailsRequest setMaxResults(Integer maxResults) {
        this.maxResults = maxResults;
        return this;
    }
    public Integer getMaxResults() {
        return this.maxResults;
    }

    public ListOrgMessageOpenSceneGroupsArchiveDetailsRequest setNextToken(String nextToken) {
        this.nextToken = nextToken;
        return this;
    }
    public String getNextToken() {
        return this.nextToken;
    }

    public ListOrgMessageOpenSceneGroupsArchiveDetailsRequest setStartTime(Long startTime) {
        this.startTime = startTime;
        return this;
    }
    public Long getStartTime() {
        return this.startTime;
    }

    public ListOrgMessageOpenSceneGroupsArchiveDetailsRequest setTemplateId(String templateId) {
        this.templateId = templateId;
        return this;
    }
    public String getTemplateId() {
        return this.templateId;
    }

}
