<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\QuerySignFlowDetailResponseBody\result\data;

use AlibabaCloud\Tea\Model;

class templateInfo extends Model
{
    /**
     * @description 模板所属主体 ID。
     *
     * @var string
     */
    public $companyId;

    /**
     * @description 发起时主体名称快照。
     *
     * @var string
     */
    public $companyName;

    /**
     * @description 模板 ID。
     *
     * @var string
     */
    public $templateId;

    /**
     * @description 发起时模板名称快照。
     *
     * @var string
     */
    public $templateName;

    /**
     * @description 本次锁定版本 ID。
     *
     * @var string
     */
    public $versionId;
    protected $_name = [
        'companyId' => 'companyId',
        'companyName' => 'companyName',
        'templateId' => 'templateId',
        'templateName' => 'templateName',
        'versionId' => 'versionId',
    ];

    public function validate() {}

    public function toMap()
    {
        $res = [];
        if (null !== $this->companyId) {
            $res['companyId'] = $this->companyId;
        }
        if (null !== $this->companyName) {
            $res['companyName'] = $this->companyName;
        }
        if (null !== $this->templateId) {
            $res['templateId'] = $this->templateId;
        }
        if (null !== $this->templateName) {
            $res['templateName'] = $this->templateName;
        }
        if (null !== $this->versionId) {
            $res['versionId'] = $this->versionId;
        }

        return $res;
    }

    /**
     * @param array $map
     *
     * @return templateInfo
     */
    public static function fromMap($map = [])
    {
        $model = new self();
        if (isset($map['companyId'])) {
            $model->companyId = $map['companyId'];
        }
        if (isset($map['companyName'])) {
            $model->companyName = $map['companyName'];
        }
        if (isset($map['templateId'])) {
            $model->templateId = $map['templateId'];
        }
        if (isset($map['templateName'])) {
            $model->templateName = $map['templateName'];
        }
        if (isset($map['versionId'])) {
            $model->versionId = $map['versionId'];
        }

        return $model;
    }
}
